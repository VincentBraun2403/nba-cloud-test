import time
import requests
import streamlit as st

st.title("☁️ Cloud-Test für den NBA Wett-Helfer")
st.write("Prüft, welche Datenquellen vom Streamlit-Server aus erreichbar sind.")

KOPF = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36",
    "Referer": "https://www.nba.com/", "Origin": "https://www.nba.com",
    "x-nba-stats-origin": "stats", "x-nba-stats-token": "true",
}


def teste(name, url, schluessel_dienst=False):
    start = time.time()
    try:
        r = requests.get(url, headers=KOPF, timeout=15)
        dauer = time.time() - start
        if r.status_code == 200:
            st.success(f"✅ {name}: erreichbar ({dauer:.1f} s)")
            return r
        if schluessel_dienst and r.status_code in (401, 403):
            st.success(f"✅ {name}: erreichbar (ohne Schlüssel abgelehnt – das ist normal)")
        else:
            st.warning(f"⚠️ {name}: antwortet mit Code {r.status_code}")
    except Exception as fehler:
        st.error(f"❌ {name}: nicht erreichbar ({type(fehler).__name__})")
    return None


if st.button("🚀 Test starten"):
    with st.spinner("Teste ... (dauert bis zu einer Minute)"):
        live = teste("NBA Live-Spielstände (cdn.nba.com)",
                     "https://cdn.nba.com/static/json/liveData/scoreboard/todaysScoreboard_00.json")
        if live:
            spiele = live.json()["scoreboard"]["games"]
            if spiele:
                teste("NBA Spielbericht (cdn.nba.com)",
                      f"https://cdn.nba.com/static/json/liveData/boxscore/boxscore_{spiele[0]['gameId']}.json")
        teste("NBA Spielplan (cdn.nba.com)", "https://cdn.nba.com/static/json/staticData/scheduleLeagueV2.json")
        teste("ESPN Verletzungen", "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries")
        teste("ESPN Ergebnisse", "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261202")
        teste("NBA Statistiken (stats.nba.com)",
              "https://stats.nba.com/stats/leaguestandingsv3?LeagueID=00&Season=2026-27&SeasonType=Regular%20Season")
        teste("The Odds API", "https://api.the-odds-api.com/v4/sports?apiKey=test", schluessel_dienst=True)
        teste("OddsPapi", "https://api.oddspapi.io/v4/sports?apiKey=test", schluessel_dienst=True)
