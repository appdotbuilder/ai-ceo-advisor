from app.decision_service import create_decision_with_options
from app.models import DecisionCreate, DecisionOptionCreate, CostLevel, RiskLevel, ForecastType


def populate_mock_decisions():
    """Populate the database with mock decision scenarios for the AI CEO Dashboard."""

    # Decision 1: Content Strategy Pivot
    decision1 = DecisionCreate(
        title="Content Strategy Pivot: Blog vs. Video",
        context="""Our blog has been the primary driver of organic traffic for three years, but growth has plateaued. Industry analysis shows video content is capturing a significantly larger share of audience engagement and is favored by our target demographic (18-35). We must decide if we pivot resources to initiate a video content strategy.""",
        key_metrics="""**Current Blog Performance (Last 90 Days):**
• Traffic: 150k visits (-2% MoM Growth)
• Engagement: Avg. Time on Page: 1m 45s | Bounce Rate: 75%
• Lead Conversion Rate: 1.5%

**Market Analysis (AI-Scanned Data):**
• Competitor A's YouTube channel gained 100k subscribers in 6 months
• Social media shares for video content are 3x higher than for blog posts in our niche
• Estimated video production cost is 2x the blog post cost, but projected lead conversion is 3.5%

**Projected Outcomes:**
• Option A (Blog): Forecast: ~155k traffic in 90 days. Maintains brand voice but risks continued decline
• Option B (Video): Forecast: ~50k views in 90 days. Higher upfront cost but potential for viral growth and higher-value leads""",
        ai_ceo_recommendation="Recommendation: Hybrid approach. A pilot project mitigates risk while providing real-world data to validate the video strategy hypothesis.",
        confidence_level=80,
    )

    options1 = [
        DecisionOptionCreate(
            option_text="Double down on the blog. Re-invest in expert writers and SEO to try and re-ignite growth.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.LINEAR_GROWTH,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Pivot to video. Allocate 70% of the content budget to producing a high-quality video series.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Hybrid approach. Run a 3-month pilot video project with 30% of the budget, while maintaining blog output.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Defer decision. Request a deeper competitive analysis on video production costs and audience overlap.",
            cost=CostLevel.LOW,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=4,
        ),
    ]

    # Decision 2: Remote Work Policy
    decision2 = DecisionCreate(
        title="Post-Pandemic Remote Work Policy Restructure",
        context="""As pandemic restrictions have lifted, we face a critical decision about our long-term remote work policy. Employee satisfaction surveys show 78% prefer remote/hybrid work, but productivity metrics indicate some decline in cross-team collaboration. Meanwhile, our office lease expires in 6 months, presenting an opportunity to significantly reduce real estate costs.""",
        key_metrics="""**Current Workforce Data:**
• 150 employees across 3 departments
• Office utilization: 35% average daily occupancy
• Employee satisfaction with remote work: 4.2/5.0
• Estimated productivity impact: -8% for collaborative projects, +12% for individual tasks

**Financial Impact Analysis:**
• Current office lease: $45,000/month
• Potential savings with downsizing: $30,000/month ($360k annually)
• Remote work infrastructure costs: $850/employee/year
• Estimated recruitment advantage: 25% larger talent pool with remote options

**Competitive Landscape:**
• 65% of tech companies in our sector now offer fully remote or hybrid options
• Average salary expectations 8% higher for in-office requirements""",
        ai_ceo_recommendation="Recommendation: Hybrid model with 2-3 days in-office. Balances collaboration needs with employee preferences while capturing most cost savings.",
        confidence_level=75,
    )

    options2 = [
        DecisionOptionCreate(
            option_text="Return to full in-office work. Renew current lease and mandate 5 days in-office to maximize collaboration.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.DECLINE,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Go fully remote. Close the office entirely and invest savings in digital collaboration tools and team retreats.",
            cost=CostLevel.LOW,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Hybrid model. Downsize office by 60%, require 2-3 days in-office per week.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Flexible approach. Let each department choose their own remote/hybrid policy based on their needs.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=4,
        ),
    ]

    # Decision 3: AI Integration
    decision3 = DecisionCreate(
        title="AI Integration Strategy: Build vs. Buy vs. Partner",
        context="""Market pressure is mounting to integrate AI capabilities into our core product. Our engineering team has developed a proof-of-concept AI feature that shows promise, but competitors are launching AI-powered solutions at an accelerated pace. We need to decide our AI strategy: build internally, acquire/license existing solutions, or form strategic partnerships.""",
        key_metrics="""**Market Opportunity Assessment:**
• AI-enhanced products in our category command 35% price premiums
• 23% of our customer base has explicitly requested AI features
• Competitors launched AI features: Company X (8 months ago), Company Y (3 months ago)

**Internal Capability Analysis:**
• Current AI/ML team: 3 engineers (need 8-12 for full development)
• Estimated time to market with internal build: 18-24 months
• Proof-of-concept shows 40% efficiency gains in user workflows

**Financial Projections:**
• Build option: $2.1M development cost, $400k/year ongoing
• Buy/License option: $800k upfront, $150k/year licensing
• Partnership option: Revenue share 15-25%, faster time to market (6-9 months)
• Projected revenue uplift: $1.8M annually with successful AI integration""",
        ai_ceo_recommendation="Recommendation: Strategic partnership for MVP, then gradual internal capability building. This provides fastest time-to-market while developing long-term competency.",
        confidence_level=85,
    )

    options3 = [
        DecisionOptionCreate(
            option_text="Build internal AI capability. Hire 5-8 AI engineers and develop proprietary solutions over 18 months.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="License existing AI solutions. Integrate proven third-party AI APIs and white-label solutions.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Form strategic partnership. Partner with established AI company for co-developed solution.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Wait and watch. Monitor market developments for 6 months before committing to any AI strategy.",
            cost=CostLevel.LOW,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.DECLINE,
            order_index=4,
        ),
    ]

    # Decision 4: International Expansion
    decision4 = DecisionCreate(
        title="European Market Expansion: UK vs. Germany vs. Multi-Market",
        context="""Our North American market has reached 67% penetration in our target segment. International expansion is critical for continued growth. Market research has identified UK and Germany as the most promising European markets, but resource allocation will determine our approach and timeline.""",
        key_metrics="""**Market Size Analysis:**
• UK Market: $450M total addressable market, 15% growth rate, English language advantage
• German Market: $680M total addressable market, 12% growth rate, strong regulatory framework
• Combined approach: Would require $3.2M investment vs. $1.8M for single market

**Competitive Landscape:**
• UK: 3 established competitors, market fragmentation favors new entrants
• Germany: 2 dominant players control 60% market share, but premium pricing tolerance
• Localization requirements: UK (minimal), Germany (significant - language, compliance, cultural)

**Resource Requirements:**
• UK-first approach: 8 months to launch, 12-person team, $1.8M investment
• Germany-first approach: 14 months to launch, 18-person team, $2.4M investment
• Simultaneous launch: 16 months, 25-person team, $3.2M investment
• Projected ROI: UK (18 months to break-even), Germany (24 months to break-even)""",
        ai_ceo_recommendation="Recommendation: UK-first strategy. Faster market entry, lower risk, English language advantage provides learning foundation for subsequent German expansion.",
        confidence_level=72,
    )

    options4 = [
        DecisionOptionCreate(
            option_text="UK-first strategy. Launch in UK market first, then expand to Germany with learnings.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Germany-first strategy. Target the larger German market despite higher complexity and investment.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Simultaneous multi-market launch. Enter both UK and Germany markets concurrently.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Defer expansion. Focus on maximizing North American market penetration for another 12 months.",
            cost=CostLevel.LOW,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.LINEAR_GROWTH,
            order_index=4,
        ),
    ]

    # Decision 5: Product Pricing Strategy
    decision5 = DecisionCreate(
        title="SaaS Pricing Model Overhaul: Usage-Based vs. Tiered Plans",
        context="""Customer usage patterns analysis reveals significant variations in how clients use our platform. Our current flat-rate pricing model is leading to customer churn among light users and leaving money on the table from heavy users. We need to restructure our pricing to better align value with usage while maintaining revenue predictability.""",
        key_metrics="""**Current Pricing Performance:**
• Average revenue per user (ARPU): $127/month
• Customer churn rate: 8.5% monthly (12% for light users, 3% for heavy users)
• Usage distribution: 20% light users (<50 actions/month), 60% medium (50-500), 20% heavy (>500)

**Pricing Model Analysis:**
• Current flat rate: $149/month unlimited usage
• Proposed usage-based: $0.25 per action + $29 base fee
• Proposed tiered: Starter ($49/month, 200 actions), Pro ($149/month, 1000 actions), Enterprise (custom)

**Revenue Impact Projections:**
• Usage-based model: +18% revenue, +12% customer retention
• Tiered model: +8% revenue, +15% customer retention
• Risk: Implementation complexity, customer communication challenges""",
        ai_ceo_recommendation="Recommendation: Gradual transition to tiered model. Provides better revenue predictability than usage-based while addressing churn concerns.",
        confidence_level=68,
    )

    options5 = [
        DecisionOptionCreate(
            option_text="Implement usage-based pricing. Charge per action with low base fee to align pricing with value.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Introduce tiered pricing plans. Create Starter, Pro, and Enterprise tiers with different feature sets.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Hybrid approach. Offer both usage-based and tiered options, let customers choose their preference.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Maintain current pricing. Improve product features and customer success to reduce churn instead.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=4,
        ),
    ]

    # Decision 6: Security Infrastructure Investment
    decision6 = DecisionCreate(
        title="Cybersecurity Infrastructure: SOC 2 Compliance and Enterprise Sales",
        context="""We're losing enterprise deals due to lack of SOC 2 Type II compliance and advanced security features. Three major prospects (combined $2.1M ARR) have explicitly cited security requirements as blockers. However, achieving compliance requires significant infrastructure investment and ongoing operational overhead.""",
        key_metrics="""**Enterprise Sales Impact:**
• Lost deals in last 6 months: $2.1M ARR due to security requirements
• Enterprise pipeline: $8.4M ARR, 67% cite security as key evaluation criteria
• Average enterprise deal size: $47k ARR (vs. $1.5k ARR for SMB customers)

**SOC 2 Compliance Requirements:**
• Implementation timeline: 6-8 months for Type II certification
• Initial investment: $180k (consulting, tools, infrastructure upgrades)
• Ongoing operational costs: $45k annually (audits, compliance management)
• Required team expansion: 1 security engineer, 0.5 compliance specialist

**Market Positioning:**
• 78% of competitors have SOC 2 compliance
• Enterprise security features could justify 2.3x pricing premium
• Compliance also opens government and regulated industry segments""",
        ai_ceo_recommendation="Recommendation: Pursue SOC 2 compliance. The enterprise market opportunity significantly outweighs the investment, and security is becoming table stakes.",
        confidence_level=88,
    )

    options6 = [
        DecisionOptionCreate(
            option_text="Full SOC 2 compliance initiative. Invest in complete security infrastructure and certification process.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.LOW,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Basic security improvements. Implement essential security features without formal SOC 2 compliance.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Partner with security-compliant vendor. White-label or integrate with SOC 2 compliant solution.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Focus on SMB market. Avoid enterprise complexity and double down on small/medium business segment.",
            cost=CostLevel.LOW,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.LINEAR_GROWTH,
            order_index=4,
        ),
    ]

    # Decision 7: Acquisition Opportunity
    decision7 = DecisionCreate(
        title="Strategic Acquisition: CompetitorTech Acquisition Opportunity",
        context="""A key competitor, CompetitorTech, is available for acquisition due to founder retirement. This presents a rare opportunity to eliminate competition, acquire their customer base, and gain access to their proprietary analytics technology. However, the acquisition would require significant capital and integration efforts.""",
        key_metrics="""**Target Company Analysis:**
• CompetitorTech Annual Revenue: $3.2M ARR
• Customer base: 850 customers (15% overlap with our base)
• Team: 22 employees (8 engineers, 6 sales, 8 support/ops)
• Technology assets: Advanced analytics engine, 3 patents
• Market share: 12% of our target market

**Financial Terms:**
• Asking price: $8.5M (2.65x revenue multiple)
• Estimated integration costs: $1.2M over 12 months
• Customer retention risk: 20-30% churn during transition
• Synergy opportunities: $1.1M annual cost savings, $800k revenue synergies

**Strategic Impact:**
• Combined market share: 28% (vs. current 16%)
• Eliminates strongest direct competitor
• Analytics technology could enhance our product by 18 months
• Requires debt financing or Series B funding round""",
        ai_ceo_recommendation="Recommendation: Proceed with acquisition but negotiate price to $7.2M. Strategic benefits outweigh integration risks, and timing is optimal.",
        confidence_level=76,
    )

    options7 = [
        DecisionOptionCreate(
            option_text="Acquire CompetitorTech at asking price. Move quickly to close deal and begin integration planning.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Negotiate lower price. Counter-offer at $7M and extend due diligence period.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.LOW,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Asset purchase only. Acquire key technology and select customers, avoid full company integration.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Pass on acquisition. Focus resources on organic growth and internal product development.",
            cost=CostLevel.LOW,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.LINEAR_GROWTH,
            order_index=4,
        ),
    ]

    # Decision 8: Product Roadmap Priority
    decision8 = DecisionCreate(
        title="Product Roadmap Q2 Priority: Mobile App vs. API Platform vs. Analytics Suite",
        context="""We have three major product initiatives competing for our Q2 development resources. Customer requests are split across these areas, and we can only deliver one major initiative well with our current 12-person engineering team. Each option addresses different market needs and revenue opportunities.""",
        key_metrics="""**Customer Demand Analysis:**
• Mobile App: 340 customer requests, affects 60% of user base, potential $1.2M ARR uplift
• API Platform: 180 requests from enterprise clients, average deal size increase +$15k
• Analytics Suite: 220 requests, directly competitive with market leaders, $800k ARR potential

**Development Resource Requirements:**
• Mobile App: 6 months, 8 engineers, $480k development cost
• API Platform: 4 months, 6 engineers, $320k development cost  
• Analytics Suite: 8 months, 10 engineers, $640k development cost

**Competitive Timeline Pressure:**
• Mobile App: 2 competitors launching mobile solutions in Q3
• API Platform: Growing enterprise demands, 6-month window before competitors
• Analytics Suite: Market leader vulnerable due to recent security issues""",
        ai_ceo_recommendation="Recommendation: API Platform first. Fastest to market, highest revenue impact per development hour, and strengthens enterprise positioning for future growth.",
        confidence_level=78,
    )

    options8 = [
        DecisionOptionCreate(
            option_text="Prioritize Mobile App development. Focus on mobile-first user experience to capture growing mobile usage.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Build API Platform first. Enable enterprise integrations and developer ecosystem growth.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Develop Analytics Suite. Compete directly with market leaders in data visualization and insights.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Split resources across all three. Deliver minimal viable versions of each initiative.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.DECLINE,
            order_index=4,
        ),
    ]

    # Decision 9: Customer Support Strategy
    decision9 = DecisionCreate(
        title="Customer Support Scaling: In-House vs. Outsourced vs. AI-First Support",
        context="""Our customer support team is overwhelmed with a 47% increase in ticket volume over the past quarter. Response times have increased to 18 hours average, and customer satisfaction scores have dropped from 4.1 to 3.4. We need to scale support operations while maintaining quality and controlling costs.""",
        key_metrics="""**Current Support Performance:**
• Monthly ticket volume: 2,840 tickets (+47% QoQ)
• Average response time: 18 hours (target: <4 hours)
• Customer satisfaction: 3.4/5.0 (down from 4.1)
• Current team: 4 support agents, 1 manager

**Scaling Options Analysis:**
• In-house expansion: Hire 6 additional agents, $420k annual cost
• Outsourced solution: 24/7 coverage, $280k annual cost, but quality concerns
• AI-first approach: Chatbot handles 70% of queries, 2 human agents for complex issues, $180k setup + $150k annual

**Customer Impact Projections:**
• In-house: Response time <2 hours, satisfaction 4.3/5.0
• Outsourced: Response time <6 hours, satisfaction 3.8/5.0  
• AI-first: Response time <1 hour for simple queries, <4 hours for complex, satisfaction 4.0/5.0""",
        ai_ceo_recommendation="Recommendation: AI-first approach with selective human oversight. Modern customers expect instant responses, and AI can handle majority of queries effectively.",
        confidence_level=73,
    )

    options9 = [
        DecisionOptionCreate(
            option_text="Expand in-house team. Hire 6 additional support agents and upgrade tooling for premium customer experience.",
            cost=CostLevel.VERY_HIGH,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Outsource to specialized support vendor. Partner with experienced customer support company for 24/7 coverage.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=2,
        ),
        DecisionOptionCreate(
            option_text="Implement AI-first support system. Deploy advanced chatbot with human escalation for complex issues.",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="Hybrid approach. Add 3 in-house agents plus AI chatbot for after-hours support.",
            cost=CostLevel.HIGH,
            risk=RiskLevel.LOW,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=4,
        ),
    ]

    # Create all decisions
    decisions = [
        (decision1, options1),
        (decision2, options2),
        (decision3, options3),
        (decision4, options4),
        (decision5, options5),
        (decision6, options6),
        (decision7, options7),
        (decision8, options8),
        (decision9, options9),
    ]

    created_decisions = []
    for decision, options in decisions:
        created_decision = create_decision_with_options(decision, options)
        created_decisions.append(created_decision)

    return created_decisions


if __name__ == "__main__":
    # For testing purposes
    decisions = populate_mock_decisions()
