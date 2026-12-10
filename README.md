# Exadel LinkedIn Revenue Intelligence

A portfolio-ready consulting and analytics project that turns LinkedIn post data into commercial insights and a measurable B2B social-media strategy.

## Business question

How can Exadel use LinkedIn to move enterprise audiences from awareness to qualified sales conversations and measurable pipeline?

## Why this project matters

Exadel positions itself as a global software consulting and development company focused on technology-driven business impact. Public posts frequently use AI, engineering productivity, transformation and customer-outcome messaging. This repository provides a transparent framework for testing which themes, formats, personas and calls to action are associated with stronger commercial outcomes.

## What the repository contains

- A post-level LinkedIn analytics schema
- Python calculations for engagement and funnel metrics
- A Streamlit dashboard
- Segment comparisons by topic, format, industry, persona, funnel stage and CTA
- A commercial content strategy
- CV-ready project wording
- Tests and clear data limitations

## Data ethics and limitations

The included example is a public post observation, not a complete LinkedIn analytics export. Zeroes represent unavailable metrics, not confirmed zero performance. Use only data that you are authorised to access. Do not scrape restricted content or claim causal sales impact without an agreed attribution method.

## Metrics

- Engagement rate = (reactions + comments + reposts + clicks) / impressions
- Conversation rate = comments / impressions
- Amplification rate = reposts / impressions
- CTR = clicks / impressions
- Landing conversion = form completions / landing-page visits
- Lead qualification = SQLs / MQLs
- Meeting conversion = meetings / form completions
- Opportunity conversion = opportunities / SQLs

All zero denominators return 0 rather than an invalid value.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Run the batch analysis:

```bash
python src/analyse.py data/linkedin_posts_template.csv
```

Run tests:

```bash
pytest
```

## Suggested analysis workflow

1. Export authorised LinkedIn Page Analytics data.
2. Add CRM outcomes using a documented campaign or lead-source key.
3. Classify each post by topic, industry, persona, funnel stage and CTA.
4. Run the analysis and inspect segment-level patterns.
5. Form hypotheses, such as outcome-led case studies achieving higher CTR than broad capability posts.
6. Test recommendations through a four-week content sprint.
7. Report results without overstating causation.

## Strategy recommendations to test

- Lead with the buyer's commercial problem, not the technology.
- Turn customer outcomes into executive-friendly case-study content.
- Use expert-led posts to explain governance, implementation and measurable value.
- Create industry-specific lead magnets and consultation calls to action.
- Balance awareness with consideration and decision-stage content.
- Measure the full journey: post, click, landing page, lead, meeting and opportunity.

## Four-week campaign

**Theme: From AI experiment to measurable enterprise value**

- Week 1: Identify production barriers through a thought-leadership post and poll.
- Week 2: Publish an outcome-led case study and supporting carousel.
- Week 3: Explain governance and measurement through expert content and a scorecard.
- Week 4: Publish an industry-specific use case with a discovery-session CTA.

## Public source examples

- Exadel company posts: https://www.linkedin.com/company/exadel/posts/
- Engineering capacity post: https://www.linkedin.com/posts/exadel_creating-delivery-leverage-for-a-legacy-fs-activity-7483486847130570752-3GQB
- Unified AI adoption post: https://www.linkedin.com/posts/exadel_case-study-unifying-ai-adoption-at-global-activity-7409204937613746176-cLmp
- Agentic SDLC post: https://www.linkedin.com/posts/exadel_agentic-ai-across-the-software-development-activity-7465385052172996609-mmM8

## CV wording

See [docs/CV_WORDING.md](docs/CV_WORDING.md) for a detailed and concise version.

## Portfolio positioning

Present this as a commercial transformation prototype, not simply a social-media dashboard. It demonstrates research, data modelling, business-case thinking, customer-journey analysis, dashboard prototyping and evidence-led recommendations.
