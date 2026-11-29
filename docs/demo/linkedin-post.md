In March 2023, Silicon Valley Bank (SVB), a California bank that served tech startups, collapsed after customers pulled $42 billion in a single day. It was the second-largest bank failure in US history at the time, and the warning signs had been in its public filings for months.

So I built Canary: a model that reads every US bank's quarterly FDIC filings and ranks them by risk of failure. The name comes from coal mines: miners carried canaries underground because the birds reacted to toxic gas before people did, so a sick canary was the warning to get out. **Canary is that warning for banks.**

I trained the model only on data from before 2015, then tested it once on 2016–2024, years it had never seen. **It caught 21 of 29 failing banks**, most of them 9–12 months early.

**But it missed SVB**, the bank that inspired it. Most of the failures it learned from came from the 2008 crisis, when banks went under because borrowers stopped repaying their loans. SVB's loans were fine. It failed because its bonds lost value and its customers panicked and pulled their money out. The model had never seen a failure like that, so it didn't recognize one.

I also built three AI agents with Claude that write a risk report on 100 banks: one studies the bank's trends, one compares it with similar banks, and one writes the final memo. Because AI can make up numbers, **code checks every figure they cite** against the bank's real data and rejects anything it can't trace.

Built with Python, AWS, dbt, XGBoost and Claude.

Look up any bank: canarybank.streamlit.app
Code: github.com/vfabuluje/Canary

Research tool, not financial advice.
