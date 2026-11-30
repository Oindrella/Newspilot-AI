# NewsPilot AI

Windows-first personal business-news prototype.

## Install
1. Install Python 3.11+.
2. Open PowerShell in this folder.
3. Run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and add your OpenAI API key if you have one. Never share the key or commit `.env`.

## Run dashboard
```powershell
streamlit run app.py
```
Open the localhost URL printed in the terminal (usually http://localhost:8501).

## Run background desktop alerts
Open a second terminal in this folder, activate the venv, then:
```powershell
python worker.py
```
Keep this process running. Closing the dashboard does not stop the worker; closing the worker does. For startup at sign-in, configure Windows Task Scheduler to launch `run_worker.bat` after testing manually.

## Agent capabilities and limitations
The agent classifies incoming business stories, assigns priority, names potentially affected sectors and decides whether to notify or save. Material RBI monetary-policy changes are promoted to High priority and monitored, including when no API key is configured. With an API key, the model can also assess the feed item alongside retrieved research snippets.

High-priority stories trigger a Google News RSS search. The database keeps the linked source titles and snippets with each story. The worker periodically searches again for monitored stories, stores new result links as follow-ups and can send desktop alerts for those developments. Duplicate feed items and duplicate follow-up links are suppressed. The dashboard shows today's saved briefing, sectors, research and subsequent updates.

Research is based on search-result metadata and snippets, not full-text verification. RSS and search availability, terms and formats can change; sources may be incomplete or stale. This personal-use prototype stores limited metadata and links to original reporting rather than republishing articles. Verify important claims at the source; summaries are not investment advice.
