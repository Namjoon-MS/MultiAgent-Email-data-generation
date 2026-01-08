import asyncio
import json
from typing import List, Dict, Any, Optional, Sequence, AsyncGenerator, Union
from autogen_agentchat.messages import ChatMessage
from autogen_core import CancellationToken
from autogen_core.models import ChatCompletionClient, CreateResult, RequestUsage, ModelCapabilities

from llm_util import LLMClient

class LLMChatCompletionClient(ChatCompletionClient):
    """
    LLMClient를 AutoGen과 호환되도록 래핑하는 어댑터 (Tool Calling 지원)
    """
    def __init__(
        self,
        model: str = "dev-gpt-5-reasoning",
        max_tokens: int = 2048,
        temperature: float = 1.0,
    ):
        self._llm_client = LLMClient()
        self._model = model
        self._max_tokens = max_tokens
        self._temperature = temperature
        self._total_usage = RequestUsage(prompt_tokens=0, completion_tokens=0)
    
    async def create(
        self,
        messages: Sequence[ChatMessage],
        *,
        tools: Sequence[Any] = [],
        json_output: Optional[bool] = None,
        extra_create_args: Dict[str, Any] = {},
        cancellation_token: Optional[CancellationToken] = None,
    ) -> CreateResult:
        """
        AutoGen이 호출하는 핵심 메서드 - Tool Calling 지원
        """
        for i, tool in enumerate(tools):
            print(f"Tool {i}: Type={type(tool)}")
            if isinstance(tool, dict):
                print(f"  Dict keys: {tool.keys()}")
        
        # 1. ChatMessage를 dict 형식으로 변환
        formatted_messages = []
        for msg in messages:
            if hasattr(msg, 'content') and hasattr(msg, 'source'):
                # source 기반 role 결정
                if msg.source == "user":
                    role = "user"
                elif msg.source in ["assistant", self._model, "weather_agent"]:
                    role = "assistant"
                else:
                    role = "system"
                    
                formatted_messages.append({
                    "role": role,
                    "content": msg.content
                })
            elif hasattr(msg, 'content'):
                # SystemMessage
                formatted_messages.append({
                    "role": "system",
                    "content": msg.content
                })
                
        # 2. 요청 데이터 구성
        request_data = {
            "messages": formatted_messages,
            "max_completion_tokens": extra_create_args.get("max_tokens", self._max_tokens),
        }
        
        # 3. Tools 처리 - AutoGen이 dict로 전달
        if tools:
            formatted_tools = []
            for tool in tools:
                if isinstance(tool, dict):
                    # AutoGen이 전달한 dict를 OpenAI 형식으로 변환
                    formatted_tools.append({
                        "type": "function",
                        "function": tool
                    })
            
            if formatted_tools:
                request_data["tools"] = formatted_tools
                # tool_choice를 auto로 설정하여 모델이 tool을 사용하도록 유도
                request_data["tool_choice"] = "auto"
        
        # 4. LLMClient를 통해 요청
        response = await asyncio.to_thread(
            self._llm_client.send_request,
            self._model,
            request_data
        )
        
        # 5. 응답 처리
        message = response["choices"][0]["message"]
        raw_finish_reason = response["choices"][0].get("finish_reason", "stop")
        
        # 6. Tool calls 처리
        if "tool_calls" in message and message["tool_calls"]:
            # AutoGen이 기대하는 형식으로 FunctionCall 구성
            # AutoGen의 FunctionCall을 찾아서 import 시도
            try:
                from autogen_core.models._types import FunctionCall
                function_calls = []
                for tc in message["tool_calls"]:
                    function_calls.append(FunctionCall(
                        id=tc["id"],
                        name=tc["function"]["name"],
                        arguments=tc["function"]["arguments"],
                    ))
                content = function_calls
                finish_reason = "function_calls"
            except ImportError:
                # FunctionCall을 import할 수 없는 경우, dict 형식으로 시도
                print("WARNING: Could not import FunctionCall, using dict format")
                function_calls = []
                for tc in message["tool_calls"]:
                    function_calls.append({
                        "id": tc["id"],
                        "name": tc["function"]["name"],
                        "arguments": tc["function"]["arguments"],
                    })
                content = function_calls
                finish_reason = "function_calls"
        else:
            # 일반 텍스트 응답
            content = message.get("content", "") or ""
            finish_reason = raw_finish_reason if raw_finish_reason in ["stop", "length", "content_filter"] else "stop"

        # 7. 사용량 계산
        usage = RequestUsage(
            prompt_tokens=response.get("usage", {}).get("prompt_tokens", 0),
            completion_tokens=response.get("usage", {}).get("completion_tokens", 0),
        )
        
        self._total_usage = RequestUsage(
            prompt_tokens=self._total_usage.prompt_tokens + usage.prompt_tokens,
            completion_tokens=self._total_usage.completion_tokens + usage.completion_tokens,
        )
        
        #print(f"\n=== DEBUG: Returning CreateResult with content type: {type(content)} ===")
        
        # 8. CreateResult 반환
        return CreateResult(
            content=content,
            usage=usage,
            finish_reason=finish_reason,
            cached=False,
        )
    
    async def create_stream(
        self,
        messages: Sequence[ChatMessage],
        *,
        tools: Sequence[Any] = [],
        json_output: Optional[bool] = None,
        extra_create_args: Dict[str, Any] = {},
        cancellation_token: Optional[CancellationToken] = None,
    ) -> AsyncGenerator[Union[str, CreateResult], None]:
        """스트리밍 - 일반 create를 호출"""
        result = await self.create(
            messages,
            tools=tools,
            json_output=json_output,
            extra_create_args=extra_create_args,
            cancellation_token=cancellation_token,
        )
        yield result
    
    @property
    def capabilities(self) -> ModelCapabilities:
        """모델의 기능 - Tool Calling 지원"""
        return ModelCapabilities(
            function_calling=True,  # Tool calling 지원
            json_output=False,
            vision=False,
        )
    
    def count_tokens(self, messages: Sequence[ChatMessage]) -> int:
        """토큰 수 추정"""
        total = 0
        for msg in messages:
            if hasattr(msg, 'content'):
                content_str = str(msg.content) if msg.content else ""
                total += len(content_str.split()) * 2
        return total
    
    def remaining_tokens(self, messages: Sequence[ChatMessage]) -> int:
        """남은 토큰 수"""
        return 128000 - self.count_tokens(messages)
    
    def total_usage(self) -> RequestUsage:
        """총 사용량"""
        return self._total_usage
    
    def actual_usage(self) -> RequestUsage:
        """실제 사용량"""
        return self._total_usage
    
    @property
    def model_info(self) -> Dict[str, Any]:
        """모델 정보"""
        return {
            "model": self._model,
            "provider": "internal-msal-llm",
            "vision": False,
            "function_calling": True,  # Tool calling 지원
            "json_output": False,
        }
    
    async def close(self) -> None:
        """정리 작업"""
        pass