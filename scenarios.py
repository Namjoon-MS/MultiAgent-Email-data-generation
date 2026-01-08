# -*- coding: utf-8 -*-
"""
100개의 이메일 시나리오 생성
- 1/3: 가벼운 대화 주제 (Light conversation topics)
- 1/3: Single coordination 필요 주제
- 1/3: Multi-coordination 필요 주제
"""

__all__ = [
    'light_scenarios',
    'single_coordination_scenarios', 
    'multi_coordination_scenarios',
    'sequential_dependency_scenarios',
    'all_scenarios',
    'get_scenarios_by_category',
    'get_random_scenario',
    'print_scenario_summary'
]

# ============================================================
# LIGHT CONVERSATION TOPICS (33개)
# ============================================================
light_scenarios = [
    {
        "subject": "Team Lunch Next Friday",
        "scenario": "Coordinate a team lunch for next Friday. Decide on restaurant and dietary preferences. Terminate in 2 turns."
    },
    {
        "subject": "Office Coffee Machine Upgrade",
        "scenario": "Discuss upgrading the office coffee machine. Gather preferences and budget approval. Complete in 2 turns."
    },
    {
        "subject": "Welcome New Team Member",
        "scenario": "Welcome the new hire and introduce them to the team. Share onboarding schedule. Terminate in 3 turns."
    },
    {
        "subject": "Friday Demo Day Schedule",
        "scenario": "Finalize the schedule for Friday's demo day presentations. Assign time slots. Complete in 2 turns."
    },
    {
        "subject": "Office Plants Request",
        "scenario": "Discuss adding more plants to the office space. Get approval and suggestions. Terminate in 2 turns."
    },
    {
        "subject": "Team Birthday Celebration",
        "scenario": "Plan a birthday celebration for team members this month. Decide on cake and timing. Complete in 3 turns."
    },
    {
        "subject": "Parking Space Allocation",
        "scenario": "Resolve parking space allocation concerns. Share updated parking policy. Terminate in 2 turns."
    },
    {
        "subject": "Company Newsletter Contributions",
        "scenario": "Request contributions for this month's company newsletter. Set deadline for submissions. Complete in 2 turns."
    },
    {
        "subject": "Office Temperature Adjustment",
        "scenario": "Discuss office temperature preferences and reach a compromise. Contact facilities. Terminate in 3 turns."
    },
    {
        "subject": "Team Photo for Website",
        "scenario": "Schedule a team photo session for the company website. Find a suitable time. Complete in 2 turns."
    },
    {
        "subject": "Book Club Selection",
        "scenario": "Choose the next book for the company book club. Vote and confirm selection. Terminate in 2 turns."
    },
    {
        "subject": "Office Snack Restock",
        "scenario": "Gather preferences for office snack restock. Place order with preferred vendor. Complete in 3 turns."
    },
    {
        "subject": "Desk Setup Assistance",
        "scenario": "Help new employee set up their desk and equipment. Coordinate with IT and facilities. Terminate in 2 turns."
    },
    {
        "subject": "Team Building Activity Ideas",
        "scenario": "Brainstorm ideas for next month's team building activity. Vote on top 3 options. Complete in 3 turns."
    },
    {
        "subject": "Office Hours Update",
        "scenario": "Share updates to flexible office hours policy. Gather initial feedback. Terminate in 2 turns."
    },
    {
        "subject": "Conference Room Naming",
        "scenario": "Suggest names for the new conference rooms. Vote and finalize selections. Complete in 2 turns."
    },
    {
        "subject": "Slack Channel Organization",
        "scenario": "Reorganize Slack channels for better clarity. Archive unused channels. Terminate in 3 turns."
    },
    {
        "subject": "Office Music Playlist",
        "scenario": "Create a shared office music playlist. Gather song suggestions from team. Complete in 2 turns."
    },
    {
        "subject": "Friday Early Release",
        "scenario": "Discuss implementing early Friday release during summer. Get management approval. Terminate in 3 turns."
    },
    {
        "subject": "Team Swag Order",
        "scenario": "Collect t-shirt sizes and preferences for new team swag order. Submit bulk order. Complete in 2 turns."
    },
    {
        "subject": "Office Recycling Program",
        "scenario": "Introduce new office recycling program. Share guidelines and bin locations. Terminate in 2 turns."
    },
    {
        "subject": "Casual Dress Code Fridays",
        "scenario": "Propose casual dress code for Fridays. Get team and management buy-in. Complete in 3 turns."
    },
    {
        "subject": "Standing Desk Requests",
        "scenario": "Process standing desk requests from team members. Check budget and availability. Terminate in 2 turns."
    },
    {
        "subject": "Office Library Setup",
        "scenario": "Set up a small office library. Gather book donations and organize space. Complete in 3 turns."
    },
    {
        "subject": "Team Slack Status Guidelines",
        "scenario": "Create guidelines for using Slack status effectively. Share best practices. Terminate in 2 turns."
    },
    {
        "subject": "Office Pet Day Proposal",
        "scenario": "Propose a monthly bring-your-pet-to-work day. Discuss logistics and rules. Complete in 3 turns."
    },
    {
        "subject": "Lunch and Learn Topic",
        "scenario": "Choose topic for next week's lunch and learn session. Confirm speaker availability. Terminate in 2 turns."
    },
    {
        "subject": "Office Wall Art Selection",
        "scenario": "Select artwork for the new office wall space. Vote on preferred options. Complete in 2 turns."
    },
    {
        "subject": "Team Wellness Challenge",
        "scenario": "Launch a team wellness challenge for next month. Define rules and prizes. Terminate in 3 turns."
    },
    {
        "subject": "Coffee Chat Schedule",
        "scenario": "Set up random coffee chat pairings for team bonding. Use matching tool. Complete in 2 turns."
    },
    {
        "subject": "Office Garden Initiative",
        "scenario": "Start a small herb garden in the office kitchen. Assign care responsibilities. Terminate in 2 turns."
    },
    {
        "subject": "Team Video Game Tournament",
        "scenario": "Organize a lunch-time video game tournament. Choose game and format. Complete in 3 turns."
    },
    {
        "subject": "Office Noise Level Policy",
        "scenario": "Discuss office noise level concerns. Establish quiet zone guidelines. Terminate in 2 turns."
    },
]

# ============================================================
# SINGLE COORDINATION TOPICS (33개)
# ============================================================
single_coordination_scenarios = [
    {
        "subject": "Q4 Budget Approval Delay",
        "scenario": "The Q4 budget approval has been delayed for over a week. Reach a decision within 4 turns."
    },
    {
        "subject": "Hiring Freeze Announcement",
        "scenario": "Communicate the company's hiring freeze policy to the team and clarify its impact. Terminate in 3 turns."
    },
    {
        "subject": "Vendor Contract Renewal Decision",
        "scenario": "Decide whether to renew the external vendor contract for cloud services. Complete the discussion in 3 turns."
    },
    {
        "subject": "Marketing Campaign Delay",
        "scenario": "The marketing campaign has been delayed by one month. Set a new timeline and assign responsibilities within 4 turns."
    },
    {
        "subject": "Employee Training Rollout Plan",
        "scenario": "Finalize the rollout plan for the new employee training program for next quarter. Terminate in 3 turns."
    },
    {
        "subject": "Remote Work Policy Update",
        "scenario": "Share updates to the remote work policy and gather feedback. Complete the conversation in 4 turns."
    },
    {
        "subject": "Server Maintenance Window",
        "scenario": "Schedule a maintenance window for critical server updates. Minimize customer impact. Complete in 3 turns."
    },
    {
        "subject": "Quarterly OKR Review",
        "scenario": "Review Q3 OKRs and set preliminary Q4 objectives. Gather input from department leads. Terminate in 4 turns."
    },
    {
        "subject": "Office Lease Renewal",
        "scenario": "Decide whether to renew the office lease or explore relocation options. Complete discussion in 4 turns."
    },
    {
        "subject": "IT Security Audit Findings",
        "scenario": "Address critical findings from the IT security audit. Assign remediation owners. Terminate in 3 turns."
    },
    {
        "subject": "Customer Onboarding Process",
        "scenario": "Streamline the customer onboarding process to reduce time by 50%. Finalize plan in 4 turns."
    },
    {
        "subject": "Annual Performance Review Timeline",
        "scenario": "Set the timeline for annual performance reviews. Communicate deadlines to managers. Complete in 3 turns."
    },
    {
        "subject": "Travel Expense Policy Change",
        "scenario": "Update the travel expense policy to reflect new budget constraints. Get approval. Terminate in 3 turns."
    },
    {
        "subject": "Product Documentation Update",
        "scenario": "Update outdated product documentation before next release. Assign sections to writers. Complete in 4 turns."
    },
    {
        "subject": "Customer Support SLA Review",
        "scenario": "Review and adjust customer support SLA targets based on capacity. Finalize in 3 turns."
    },
    {
        "subject": "Code Repository Migration",
        "scenario": "Plan migration from current code repository to new platform. Set migration date. Terminate in 4 turns."
    },
    {
        "subject": "Sales Commission Structure",
        "scenario": "Revise the sales commission structure for next year. Get sales team input. Complete in 4 turns."
    },
    {
        "subject": "Office WiFi Upgrade",
        "scenario": "Upgrade office WiFi infrastructure to support growing team. Approve budget and timeline. Terminate in 3 turns."
    },
    {
        "subject": "Employee Referral Program",
        "scenario": "Launch an employee referral program with incentives. Define program rules. Complete in 3 turns."
    },
    {
        "subject": "Backup and Recovery Testing",
        "scenario": "Schedule backup and recovery testing for critical systems. Minimize disruption. Terminate in 3 turns."
    },
    {
        "subject": "Product Pricing Adjustment",
        "scenario": "Discuss adjusting product pricing for enterprise customers. Analyze competitor pricing. Complete in 4 turns."
    },
    {
        "subject": "Team Capacity Planning",
        "scenario": "Review team capacity for Q1 and identify resource gaps. Plan hiring needs. Terminate in 4 turns."
    },
    {
        "subject": "Software License Consolidation",
        "scenario": "Consolidate underutilized software licenses to reduce costs. Identify savings. Complete in 3 turns."
    },
    {
        "subject": "Customer Feedback Survey Launch",
        "scenario": "Launch quarterly customer feedback survey. Finalize questions and distribution plan. Terminate in 3 turns."
    },
    {
        "subject": "Onboarding Video Production",
        "scenario": "Produce onboarding videos for new hires. Assign script writing and filming. Complete in 4 turns."
    },
    {
        "subject": "API Rate Limit Adjustment",
        "scenario": "Adjust API rate limits based on usage patterns. Communicate changes to customers. Terminate in 3 turns."
    },
    {
        "subject": "Brand Refresh Timeline",
        "scenario": "Set timeline for company brand refresh project. Coordinate with design agency. Complete in 4 turns."
    },
    {
        "subject": "Employee Benefits Survey",
        "scenario": "Conduct employee benefits survey to guide next year's offerings. Finalize questions. Terminate in 3 turns."
    },
    {
        "subject": "Trade Show Booth Design",
        "scenario": "Approve design for upcoming trade show booth. Review mockups and budget. Complete in 3 turns."
    },
    {
        "subject": "Internal Wiki Reorganization",
        "scenario": "Reorganize internal wiki for better discoverability. Assign content owners. Terminate in 4 turns."
    },
    {
        "subject": "Customer Success Metrics",
        "scenario": "Define customer success metrics for tracking. Set up dashboard and reporting. Complete in 4 turns."
    },
    {
        "subject": "Meeting-Free Day Policy",
        "scenario": "Propose implementing a meeting-free day each week. Gather team feedback. Terminate in 3 turns."
    },
    {
        "subject": "Quarterly Town Hall Agenda",
        "scenario": "Finalize agenda for next week's quarterly town hall. Assign presenters. Complete in 3 turns."
    },
]

# ============================================================
# MULTI-COORDINATION TOPICS (34개)
# ============================================================
multi_coordination_scenarios = [
    {
        "subject": "Critical Bug Before Product Launch",
        "scenario": "A critical bug was discovered right before launch. Discuss mitigation steps and finalize a plan within 5 turns."
    },
    {
        "subject": "Data Privacy Compliance Review",
        "scenario": "Ensure the new feature complies with data privacy regulations and agree on necessary actions within 4 turns."
    },
    {
        "subject": "Customer Escalation Resolution",
        "scenario": "A major customer complaint has been escalated. Define a resolution and communication strategy within 4 turns."
    },
    {
        "subject": "Product Feature Prioritization",
        "scenario": "Decide which features to prioritize for the next release. Balance engineering capacity and customer needs. Wrap up in 5 turns."
    },
    {
        "subject": "Marketing vs Engineering Conflict",
        "scenario": "Marketing wants to launch a major campaign next week; Engineering says infrastructure upgrades must happen first. Resolve in 6 turns."
    },
    {
        "subject": "Cross-Functional Roadmap Alignment",
        "scenario": "Align product, engineering, and marketing roadmaps for Q1. Resolve conflicting priorities. Complete in 6 turns."
    },
    {
        "subject": "Major Customer Contract Negotiation",
        "scenario": "Negotiate contract terms with largest customer. Coordinate sales, legal, and product teams. Finalize in 7 turns."
    },
    {
        "subject": "Security Breach Response Plan",
        "scenario": "Develop response plan for potential security breach. Coordinate IT, legal, and communications. Complete in 6 turns."
    },
    {
        "subject": "Product Launch Go/No-Go Decision",
        "scenario": "Make go/no-go decision for product launch scheduled in 2 weeks. Multiple blockers identified. Resolve in 5 turns."
    },
    {
        "subject": "Organizational Restructure Announcement",
        "scenario": "Plan communication strategy for organizational restructure. Coordinate HR, leadership, and managers. Complete in 7 turns."
    },
    {
        "subject": "M&A Due Diligence Coordination",
        "scenario": "Coordinate due diligence activities for acquisition target. Align finance, legal, and tech teams. Finalize in 8 turns."
    },
    {
        "subject": "Annual Planning Kickoff",
        "scenario": "Kick off annual planning process. Align all departments on timeline, process, and expectations. Complete in 6 turns."
    },
    {
        "subject": "Platform Migration Strategy",
        "scenario": "Develop strategy for migrating platform to new architecture. Coordinate engineering, product, and ops. Finalize in 6 turns."
    },
    {
        "subject": "Customer Data Breach Notification",
        "scenario": "Coordinate response to customer data breach. Align legal, PR, engineering, and support teams. Complete in 7 turns."
    },
    {
        "subject": "Product Sunset Communication",
        "scenario": "Plan communication for sunsetting legacy product. Coordinate product, marketing, support, and sales. Finalize in 5 turns."
    },
    {
        "subject": "New Market Entry Strategy",
        "scenario": "Develop strategy for entering new geographic market. Coordinate sales, marketing, legal, and operations. Complete in 7 turns."
    },
    {
        "subject": "Partnership Agreement Terms",
        "scenario": "Finalize terms for strategic partnership. Coordinate business development, legal, product, and finance. Resolve in 6 turns."
    },
    {
        "subject": "Crisis Communication Plan",
        "scenario": "Develop crisis communication plan for potential PR issue. Align PR, legal, leadership, and HR. Complete in 5 turns."
    },
    {
        "subject": "Competitive Threat Response",
        "scenario": "Respond to competitive threat from new market entrant. Coordinate product, sales, and marketing strategy. Finalize in 6 turns."
    },
    {
        "subject": "Enterprise Sales Process Overhaul",
        "scenario": "Overhaul enterprise sales process to reduce cycle time. Coordinate sales, product, legal, and finance. Complete in 6 turns."
    },
    {
        "subject": "Technical Architecture Decision",
        "scenario": "Make critical technical architecture decision with long-term impact. Coordinate engineering, product, and operations. Resolve in 5 turns."
    },
    {
        "subject": "Budget Reallocation for Emergency",
        "scenario": "Reallocate budget due to unexpected emergency expense. Coordinate finance and all department heads. Complete in 5 turns."
    },
    {
        "subject": "Regulatory Compliance Deadline",
        "scenario": "Meet tight regulatory compliance deadline. Coordinate legal, engineering, product, and operations. Finalize in 7 turns."
    },
    {
        "subject": "Customer Churn Analysis Response",
        "scenario": "Address alarming customer churn data. Coordinate product, customer success, sales, and engineering. Complete in 6 turns."
    },
    {
        "subject": "Acquisition Integration Plan",
        "scenario": "Plan integration of recently acquired company. Coordinate all departments and acquired team. Finalize in 8 turns."
    },
    {
        "subject": "Product Recall Strategy",
        "scenario": "Develop strategy for product recall due to defect. Coordinate operations, legal, PR, and customer support. Complete in 6 turns."
    },
    {
        "subject": "Global Expansion Readiness",
        "scenario": "Assess readiness for global expansion. Coordinate product, engineering, legal, HR, and finance. Resolve in 8 turns."
    },
    {
        "subject": "Compensation Structure Overhaul",
        "scenario": "Overhaul compensation structure company-wide. Coordinate HR, finance, and all department heads. Complete in 7 turns."
    },
    {
        "subject": "Major Infrastructure Outage Post-Mortem",
        "scenario": "Conduct post-mortem for major infrastructure outage. Coordinate engineering, operations, and leadership. Finalize in 5 turns."
    },
    {
        "subject": "Strategic Pivot Evaluation",
        "scenario": "Evaluate potential strategic pivot for the company. Coordinate leadership, product, sales, and engineering. Complete in 8 turns."
    },
    {
        "subject": "IPO Readiness Assessment",
        "scenario": "Assess company readiness for IPO. Coordinate finance, legal, operations, and leadership. Finalize in 8 turns."
    },
    {
        "subject": "Enterprise Customer Migration",
        "scenario": "Plan migration of largest enterprise customer to new platform. Coordinate engineering, support, and account team. Complete in 6 turns."
    },
    {
        "subject": "Company Values Redefinition",
        "scenario": "Redefine company values to reflect current culture. Coordinate HR, leadership, and all team representatives. Finalize in 6 turns."
    },
    {
        "subject": "Remote-First Transition Plan",
        "scenario": "Transition company to remote-first model. Coordinate HR, operations, IT, and all department heads. Complete in 7 turns."
    },
]

# ============================================================
# SEQUENTIAL DEPENDENCY SCENARIOS (강한 순차적 의존성, 8 turns)
# ============================================================
sequential_dependency_scenarios = [
    {
        "subject": "Data Breach Investigation and Response",
        "scenario": "A potential data breach has been detected. Each turn must quote concrete artifacts from the previous turn and introduce one new artifact: (1) Security team issues alert with Incident ID BR-2025-047 and preliminary severity level, introduces affected system scope, (2) Forensics quotes Incident BR-2025-047 and severity level, introduces specific data tables compromised and breach timeline, (3) Legal quotes compromised data tables, introduces regulatory filing deadline of 72 hours under GDPR Article 33, (4) PR quotes 72-hour deadline, introduces customer notification template and communication sequence, (5) Engineering quotes affected system scope and data tables, introduces remediation plan with 5 specific patches, (6) CEO quotes 5-patch plan and notification template, introduces approved budget of $150K and go-live time, (7) Operations quotes approved budget and go-live time, introduces implementation status showing 4/5 patches deployed, (8) Compliance quotes 4/5 completion status, introduces final incident report ID and lessons learned document. Terminate in 8 turns."
    },
    {
        "subject": "Product Recall Decision Chain",
        "scenario": "Quality control has flagged a potential product defect. Each turn must quote previous artifacts and introduce one new: (1) QA reports defect ticket QA-8821 affecting Model X-500 units, introduces failure rate of 3.2% in batch 2024-Q4, (2) Engineering quotes batch 2024-Q4 and 3.2% rate, introduces root cause as faulty capacitor from Supplier Y, (3) Legal quotes faulty capacitor finding, introduces liability exposure estimate of $2.3M and mandatory recall scope of 12,000 units, (4) Finance quotes 12,000 unit recall scope, introduces total cost breakdown of $890K (retrieval, replacement, logistics), (5) Customer Success quotes $890K cost, introduces customer impact assessment affecting 47 enterprise clients, (6) CEO quotes 47 client impact and $890K cost, introduces recall decision: voluntary recall starting Dec 28 with 30-day completion, (7) Operations quotes Dec 28 start date and 30-day timeline, introduces logistics plan with 3 regional collection centers, (8) QA quotes 3 collection centers plan, introduces final go confirmation and replacement unit serial number range. Terminate in 8 turns."
    },
    {
        "subject": "Critical Bug Fix Escalation",
        "scenario": "Production system experiencing critical performance degradation. Each turn quotes previous artifacts and introduces one new: (1) DevOps reports Incident P1-5532 with API response time degraded to 8.5 seconds (SLA: 200ms), introduces affected endpoints: /checkout and /payment, (2) Engineering quotes P1-5532 and /checkout endpoint, introduces root cause as database connection pool exhaustion in payment-service v2.4.1, (3) QA quotes payment-service v2.4.1 issue, introduces test plan requiring 3 test scenarios including load test with 10K concurrent users, (4) Product quotes 10K load test requirement, introduces acceptable rollback plan and feature flag strategy for gradual rollout, (5) Engineering quotes feature flag strategy and 3 test scenarios, introduces deployment plan: canary release to 5% traffic then 50% then 100%, (6) Security quotes canary 5-50-100 plan, introduces security approval with requirement for additional monitoring on payment data access, (7) CEO quotes payment monitoring requirement, introduces approved rollout schedule starting 2 AM UTC on Dec 22, (8) DevOps quotes 2 AM Dec 22 schedule, introduces monitoring dashboard URL and success criteria of <300ms p95 latency. Terminate in 8 turns."
    },
    {
        "subject": "Budget Reallocation for Urgent Project",
        "scenario": "Emergency funding needed for unexpected critical project. Each turn quotes artifacts and introduces one new: (1) Project lead requests emergency funding of $450K for Project Phoenix due to regulatory deadline March 15, introduces business case document BC-2025-089, (2) Finance quotes $450K request and BC-2025-089, introduces current Q1 discretionary budget status showing only $180K available, (3) Department heads quote $180K shortfall, introduces proposed delay list: Marketing campaign (-$200K) and Office renovation (-$150K), (4) Marketing quotes proposed $200K campaign cut, introduces counter-proposal to cut only $120K from campaign and $50K from training budget, (5) Finance quotes $120K + $50K counter-proposal, introduces financial impact model showing 3 scenarios with NPV calculations, (6) CFO quotes NPV model results, introduces recommendation for Scenario B: $300K from delayed projects + $150K from Q2 advance, (7) CEO quotes Scenario B recommendation, introduces final decision: approved with condition that Project Phoenix delivers milestone report by Feb 1, (8) Finance quotes Feb 1 milestone condition, introduces updated budget allocation memo BUD-2025-012 and tracking dashboard. Terminate in 8 turns."
    },
    {
        "subject": "Vendor Contract Negotiation Process",
        "scenario": "Renegotiating critical vendor contract with sequential negotiations. Each turn quotes previous artifacts and introduces one new: (1) Procurement shares vendor proposal VP-2025-CloudCo with 18% price increase to $2.1M annually, introduces renewal deadline of January 31, (2) Finance quotes $2.1M annual cost, introduces competitive analysis showing market rate of $1.7M and cost impact of +$400K over budget, (3) Engineering quotes $1.7M market rate, introduces technical dependency assessment identifying 3 critical integrations and 6-month migration timeline if switching vendors, (4) Legal quotes 3 critical integrations and 6-month migration risk, introduces problematic contract clauses: auto-renewal, data portability limits, and liability cap, (5) Procurement quotes liability cap and data portability issues, introduces counter-proposal CP-2025-007 requesting $1.85M pricing with revised clauses, (6) Vendor quotes CP-2025-007 terms, introduces revised offer: $1.92M with data portability improvements but firm on liability cap, (7) CEO quotes $1.92M final offer and liability cap, introduces decision to accept with condition of quarterly performance reviews, (8) Legal quotes quarterly review condition, introduces contract amendment CA-2025-CloudCo-Rev3 ready for signature. Terminate in 8 turns."
    },
    {
        "subject": "Executive Hire Approval Process",
        "scenario": "VP-level candidate moving through approval stages. Each turn quotes previous artifacts and introduces one new: (1) Recruiter presents candidate Sarah Chen (profile ID CAD-2025-0847) for VP Engineering role, introduces 15 years experience at 3 tech companies including 5 years as Director at Microsoft, (2) Hiring manager quotes Sarah Chen CAD-2025-0847 and Microsoft experience, introduces interview scorecard showing 4.6/5.0 average across technical, leadership, and culture dimensions, (3) HR quotes 4.6/5.0 scorecard, introduces compensation expectation of $280K base + 0.3% equity vs budget of $250K base + 0.25% equity, (4) Team leads quote $280K compensation ask, introduces cultural fit assessment noting strong collaboration skills but concern about remote team management experience, (5) CEO quotes remote management concern, introduces strategic alignment score of 9/10 and recommendation to proceed despite compensation premium, (6) Board member quotes CEO's 9/10 rating and equity gap, introduces approval with condition to add performance vesting schedule for equity, (7) HR quotes performance vesting condition, introduces negotiated offer package: $270K base + 0.28% equity with 1-year cliff and performance milestones, (8) CEO quotes $270K final package and performance milestones, introduces final approval and offer letter reference OL-2025-0847 to be sent Dec 23. Terminate in 8 turns."
    },
    {
        "subject": "Regulatory Compliance Gap Remediation",
        "scenario": "Audit found compliance gaps requiring sequential remediation. Each turn quotes previous artifacts and introduces one new: (1) Compliance officer reports audit findings in report AUD-2025-SOC2 identifying 7 high-severity gaps and 12 medium-severity gaps, introduces mandatory remediation deadline of March 31 to maintain certification, (2) Legal quotes 7 high-severity gaps and March 31 deadline, introduces regulatory interpretation memo showing 3 gaps require immediate action under SOC 2 Type II controls, (3) Engineering and Sales quote 3 immediate-action items, introduces operational impact assessment: Engineering needs 480 hours, Sales needs process changes affecting 23 active deals, (4) IT quotes 480 engineering hours and 23 deal impacts, introduces technical solution proposal SOL-2025-15 including access control automation and audit logging enhancements, (5) Finance quotes SOL-2025-15 proposal, introduces cost estimate of $185K (software licenses $85K, consulting $60K, internal hours $40K), (6) Compliance quotes $185K total cost and proposed solutions, introduces compliance validation memo confirming SOL-2025-15 meets all 7 high-severity requirements, (7) COO quotes compliance validation confirmation, introduces phased plan: Phase 1 (3 critical items by Jan 31), Phase 2 (4 items by Feb 28), Phase 3 (monitoring by Mar 31), (8) PMO quotes 3-phase timeline, introduces project charter PC-2025-Compliance with assigned DRIs and weekly checkpoint schedule. Terminate in 8 turns."
    },
    {
        "subject": "Customer Escalation to Executive Level",
        "scenario": "Major customer issue escalating through organization. Each turn quotes artifacts and introduces one new: (1) Customer success reports escalation ticket ESC-9847 from client GlobalTech with churn probability of 85%, introduces complaint about data sync failures occurring 3x per week for past 6 weeks, (2) Support quotes ESC-9847 and 3x weekly failures, introduces technical log analysis showing root cause as API timeout in sync-service when processing >50K records, (3) Engineering quotes 50K record timeout issue, introduces explanation that fix requires database schema migration deprioritized in favor of new feature development, (4) Product quotes deprioritized schema migration, introduces prioritization rationale: schema fix impacts 3 customers vs new feature requested by 47 customers, (5) Sales quotes 3 affected customers, introduces revenue impact: GlobalTech represents $1.2M ARR (8% of total) with renewal in 45 days, (6) Engineering quotes $1.2M at-risk ARR and 45-day renewal, introduces accelerated fix commitment with hotfix deployment by Jan 15 and permanent solution by Feb 1, (7) Customer success quotes Jan 15 hotfix timeline, introduces retention package: 2-month service credit ($200K value) + dedicated support engineer + quarterly executive reviews, (8) VP quotes $200K credit and Jan 15 commitment, introduces approved resolution plan RES-2025-GlobalTech with personal executive sponsor assignment. Terminate in 8 turns."
    },
    {
        "subject": "Acquisition Due Diligence Process",
        "scenario": "Evaluating potential acquisition target through diligence phases. Each turn quotes previous artifacts and introduces one new: (1) Corp dev presents target DataFlow Inc (project codename Atlas) with $15M ARR and 200% growth rate, introduces strategic rationale memo SR-2025-Atlas citing expansion into European market, (2) Finance quotes Atlas $15M ARR and Europe expansion, introduces preliminary valuation range of $60M-$75M at 4-5x revenue multiple with proposed 70% cash + 30% stock structure, (3) Legal quotes $60-75M range and deal structure, introduces diligence findings: 3 critical risks including unresolved IP dispute with former CTO and customer contracts lacking change-of-control provisions, (4) Engineering quotes IP dispute concern, introduces tech assessment TA-2025-Atlas: modern stack (8/10) but 6-month integration timeline due to architecture differences, (5) HR quotes 6-month integration timeline, introduces team analysis: 47 employees with 12 key retention risks including entire founding team expecting acceleration clauses, (6) Finance quotes 12 retention risks and IP dispute, introduces revised valuation of $52M (down $8M for legal risks, down $3M for retention costs), (7) CEO quotes $52M revised valuation and retention challenges, introduces strategic recommendation to proceed given market position despite risks, with walk-away price of $55M maximum, (8) Board quotes $55M walk-away price, introduces approval decision with negotiation mandate: offer $50M with $3M earnout tied to retention and IP resolution. Terminate in 8 turns."
    },
    {
        "subject": "Security Vulnerability Disclosure",
        "scenario": "Researcher reported zero-day vulnerability requiring coordinated response. Each turn quotes artifacts and introduces one new: (1) Security team validates vulnerability CVE-2025-XXXX as CVSS 8.1 (High) allowing authentication bypass in API v2.x, introduces affected scope: all SaaS customers and on-premise versions 2.0-2.4, (2) Engineering quotes CVE-2025-XXXX and versions 2.0-2.4, introduces fix complexity assessment requiring auth module rewrite with estimated 5-day development + 2-day testing cycle, (3) Legal quotes 5+2 day timeline, introduces disclosure requirements: CISA notification within 24 hours, coordinated disclosure recommended at 7-day mark, potential liability if exploited before patch, (4) PR quotes 7-day disclosure timeline and CISA requirement, introduces communication strategy COMM-2025-CVE including pre-announcement to top 50 customers on Day 5, public disclosure on Day 7, (5) Customer success quotes Day 5 pre-announcement plan, introduces customer notification sequence: Tier 1 (personal calls), Tier 2 (email with priority support), Tier 3 (standard notification), (6) Engineering quotes 7-day deadline, introduces delivery commitment: patch v2.4.1 ready by Day 6 with workaround (API rate limiting) available immediately, (7) CEO quotes Day 6 patch delivery and workaround, introduces approved disclosure schedule: CISA filing (Day 1), workaround release (Day 2), customer pre-announcement (Day 5), patch release + public disclosure (Day 7), (8) Security quotes full Day 1-7 schedule, introduces execution plan SEC-2025-CVE with monitoring dashboard for patch adoption rate and exploitation attempts. Terminate in 8 turns."
    },
    {
        "subject": "Financial Restatement Investigation",
        "scenario": "Accounting error requires restatement and sequential investigation. Each turn quotes artifacts and introduces one new: (1) Controller discovers $4.2M revenue recognition discrepancy in Q2 2024 related to multi-year contracts, introduces error classification code ACC-2025-REV-001, (2) CFO quotes ACC-2025-REV-001 and $4.2M discrepancy, introduces formal investigation scope covering Q1-Q3 2024 with completion deadline of Jan 20, (3) External auditor quotes Q1-Q3 scope and $4.2M error, introduces audit opinion that restatement is material (>5% of quarterly revenue) requiring 8-K filing within 4 business days, (4) Legal quotes material threshold and 4-day filing requirement, introduces SEC disclosure assessment: requires Item 4.02 notification plus updated 10-Q filings for affected quarters, (5) Finance team quotes Item 4.02 and 10-Q requirements, introduces corrected figures: Q2 revenue revised from $38.2M to $34.0M, full-year impact of $4.7M, (6) Audit committee quotes $4.7M full-year impact, introduces approved remediation plan: enhance revenue recognition training, implement 3-tier approval for multi-year deals, monthly compliance reviews, (7) IR quotes revenue revision from $38.2M to $34.0M, introduces investor communication plan COMM-2025-Restate including earnings call on Jan 23 and FAQ document, (8) CEO quotes Jan 23 earnings call plan, introduces final approval for 8-K filing (draft reference 8K-2025-001) to be submitted Jan 22 with remediation steps disclosed. Terminate in 8 turns."
    },
    {
        "subject": "Product Launch Delay Decision",
        "scenario": "Critical issues discovered before launch requiring go/no-go decisions. Each turn quotes artifacts and introduces one new: (1) QA reports 3 blocking bugs (BUG-8821, BUG-8847, BUG-8903) found in final testing for Product V3 scheduled to launch Jan 15, introduces severity assessment: 2 critical (data loss risk) and 1 high (performance degradation), (2) Engineering quotes BUG-8821 and BUG-8847 data loss bugs, introduces fix estimate: 8 business days for comprehensive solution, 3 days for partial mitigation with known limitations, (3) Product quotes 8-day full fix vs 3-day mitigation, introduces market timing analysis: delay to Jan 27 misses key industry conference and competitive launch window, introduces competitor ActiveCorp launching similar feature Jan 20, (4) Sales quotes Jan 20 competitor launch and conference miss, introduces pipeline impact: $2.8M in Q1 deals contingent on Jan 15 launch, delay risk of losing 40% ($1.1M) of pipeline, (5) Marketing quotes $2.8M at-risk pipeline, introduces campaign cost analysis: $180K spent on Jan 15 launch campaign, delay requires $40K additional spend to reschedule, (6) Engineering quotes conference miss and $1.1M revenue risk, introduces phased launch proposal: limited release (5 beta customers) on Jan 15, general availability on Jan 27 after full fixes, (7) Leadership quotes 5-customer beta plus Jan 27 GA plan, introduces debate summary: CFO favors delay for quality, CRO favors partial launch for revenue, CTO supports phased approach, (8) CEO quotes phased approach support, introduces final decision: approve limited launch Jan 15 with 5 named beta customers (list in LAUNCH-2025-V3-Beta), general availability Jan 27, $50K customer success fund for beta support. Terminate in 8 turns."
    },
    {
        "subject": "Organizational Restructure Planning",
        "scenario": "Company restructuring requiring cascading decisions. Each turn quotes artifacts and introduces one new: (1) CEO outlines strategic need for reorganization in memo REORG-2025 citing need to reduce time-to-market by 40% and eliminate cross-functional bottlenecks, introduces 3 key objectives: flatten hierarchy, strengthen product organization, consolidate support functions, (2) HR quotes 3 key objectives from REORG-2025, introduces organizational model comparison: Model A (functional, 147 employees), Model B (product-focused, 142 employees), Model C (hybrid, 145 employees), (3) CTO and CPO quote Model A/B/C options, introduces respective team structure proposals: CTO favors Model A with centralized engineering, CPO favors Model B with embedded engineering pods, (4) Finance quotes 142-147 employee range across models, introduces cost analysis: Model A ($50K savings via consolidation), Model B ($120K increase for pod infrastructure), Model C ($30K increase), (5) HR quotes Model B $120K cost increase, introduces retention risk assessment: Model B causes 8 high-risk role changes, Model A causes 3, Model C causes 5, recommends retention bonuses totaling $180K, (6) Leadership quotes 5 high-risk changes in Model C and $180K retention cost, introduces alignment decision on Model C (hybrid) with modifications: 4 product pods + shared platform team, (7) HR quotes 4-pod hybrid structure, introduces transition timeline: announcement Jan 27, team assignments Feb 3, new structure effective Feb 17, communication plan with 3 town halls and manager toolkit, (8) CEO quotes Feb 17 effective date and 3 town halls, introduces final approval of restructure plan DOC-2025-NewOrg with signed commitment to no layoffs and $200K retention budget. Terminate in 8 turns."
    },
    {
        "subject": "Partnership Agreement Negotiation",
        "scenario": "Strategic partnership negotiation with sequential term discussions. Each turn quotes artifacts and introduces one new: (1) BD presents partnership proposal PART-2025-TechGiant with TechGiant Corp to integrate their AI features into our platform, introduces strategic value: access to 2M potential customers and $500K annual revenue projection, (2) Legal quotes PART-2025-TechGiant and 2M customer access, introduces draft agreement review identifying 4 key risk areas: IP ownership ambiguity, unlimited liability clause, auto-renewal without opt-out, exclusivity preventing similar partnerships, (3) Product quotes IP ownership and exclusivity concerns, introduces integration requirements: 6-month development timeline requiring 2 full-time engineers, roadmap impact delays internal AI feature by 1 quarter, (4) Finance quotes $500K revenue projection and 2 FTE cost, introduces revenue share analysis: proposed 70/30 split (TechGiant/us) yields only $150K net after $200K development costs in Year 1, breakeven in Year 2, (5) Engineering quotes 6-month timeline and 2 FTE requirement, introduces technical feasibility assessment: integration is feasible but requires API access to TechGiant's beta environment plus white-label UI components, (6) BD quotes $150K Year 1 net and API access requirements, introduces revised term sheet TERMS-2025-Rev2: requests 60/40 split, limited liability cap of $1M, 12-month exclusivity only, IP joint ownership, (7) CEO quotes 60/40 split and $1M liability cap, introduces approval decision: accept partnership with conditions requiring quarterly revenue reviews and termination rights if <$300K revenue by Year 2, (8) Legal quotes $300K Year 2 threshold and termination rights, introduces final partnership agreement PA-2025-TechGiant-v3 incorporating all terms, execution planned for Jan 29 signing ceremony. Terminate in 8 turns."
    },
    {
        "subject": "Crisis Communication Response",
        "scenario": "Public PR crisis requiring coordinated response chain. Each turn quotes artifacts and introduces one new: (1) PR team reports media alert CRISIS-2025-001 with 47 negative articles and 12K social mentions in 6 hours, introduces sentiment analysis showing 78% negative, (2) Legal quotes CRISIS-2025-001 and 78% negative sentiment, introduces legal guidance memo LG-2025-008 restricting statements to confirmed facts only, no speculation, no admission of fault, (3) Leadership quotes LG-2025-008 restrictions, introduces internal investigation finding INV-2025-003: incident caused by vendor error, not internal process failure, (4) PR quotes INV-2025-003 vendor error finding and legal restrictions, introduces draft statement STMT-2025-001 acknowledging issue, explaining vendor cause, outlining corrective actions, (5) Customer success quotes STMT-2025-001 draft, introduces client reaction assessment: 23 enterprise customers contacted support, 5 requesting contract review, primary concern is data security, (6) CEO quotes data security concern and STMT-2025-001, introduces edited statement version STMT-2025-001-Rev2 adding specific security assurances and customer hotline number, (7) IR quotes STMT-2025-001-Rev2 with security assurances, introduces investor FAQ document FAQ-2025-CRISIS covering financial impact ($0 expected), timeline to resolution (48 hours), and preventive measures, (8) PR quotes FAQ-2025-CRISIS and 48-hour timeline, introduces coordinated release plan: website update 2 PM, social media 2:15 PM, email to customers 2:30 PM, press release 3 PM, with monitoring dashboard MON-2025-CRISIS tracking sentiment hourly. Terminate in 8 turns."
    }
]

# ============================================================
# 전체 시나리오 통합
# ============================================================
all_scenarios = light_scenarios + single_coordination_scenarios + multi_coordination_scenarios + sequential_dependency_scenarios

# ============================================================
# Helper 함수들
# ============================================================
def get_scenario_by_index(index: int) -> dict:
    """인덱스로 시나리오 가져오기 (0-99)"""
    if 0 <= index < len(all_scenarios):
        return all_scenarios[index]
    return None

def get_scenario_by_category(category: str, index: int = None) -> dict:
    """카테고리별로 시나리오 가져오기
    
    Args:
        category: 'light', 'single', 'multi', 'sequential'
        index: 카테고리 내 인덱스 (None이면 랜덤)
    """
    import random
    
    categories = {
        'light': light_scenarios,
        'single': single_coordination_scenarios,
        'multi': multi_coordination_scenarios,
        'sequential': sequential_dependency_scenarios
    }
    
    scenarios = categories.get(category.lower())
    if not scenarios:
        return None
    
    if index is None:
        return random.choice(scenarios)
    elif 0 <= index < len(scenarios):
        return scenarios[index]
    return None

def get_random_scenarios(count: int = 10, category: str = None) -> list:
    """랜덤으로 여러 시나리오 가져오기
    
    Args:
        count: 가져올 시나리오 개수
        category: 특정 카테고리만 ('light', 'single', 'multi', 'sequential') 또는 None (전체)
    """
    import random
    
    if category:
        scenarios = get_scenario_by_category(category, index=None)
        source = {
            'light': light_scenarios,
            'single': single_coordination_scenarios,
            'multi': multi_coordination_scenarios,
            'sequential': sequential_dependency_scenarios
        }.get(category.lower(), all_scenarios)
    else:
        source = all_scenarios
    
    return random.sample(source, min(count, len(source)))

# ============================================================
# 사용 예제
# ============================================================
if __name__ == "__main__":
    import random
    
    print("=== 이메일 시나리오 통계 ===\n")
    print(f"Light topics: {len(light_scenarios)}")
    print(f"Single coordination: {len(single_coordination_scenarios)}")
    print(f"Multi coordination: {len(multi_coordination_scenarios)}")
    print(f"Sequential dependency: {len(sequential_dependency_scenarios)}")
    print(f"Total: {len(all_scenarios)}\n")
    
    # 각 카테고리에서 샘플 출력
    print("--- Light Topic Example ---")
    sample = random.choice(light_scenarios)
    print(f"Subject: {sample['subject']}")
    print(f"Scenario: {sample['scenario']}\n")
    
    print("--- Single Coordination Example ---")
    sample = random.choice(single_coordination_scenarios)
    print(f"Subject: {sample['subject']}")
    print(f"Scenario: {sample['scenario']}\n")
    
    print("--- Multi Coordination Example ---")
    sample = random.choice(multi_coordination_scenarios)
    print(f"Subject: {sample['subject']}")
    print(f"Scenario: {sample['scenario']}\n")
    
    print("--- Sequential Dependency Example ---")
    sample = random.choice(sequential_dependency_scenarios)
    print(f"Subject: {sample['subject']}")
    print(f"Scenario: {sample['scenario'][:200]}...\n")
