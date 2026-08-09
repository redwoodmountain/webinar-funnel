"""Generate the Webinar Funnel Tracker HTML.

Run directly to regenerate with the original sample numbers:

    python3 build.py

Or import `render(...)` to bake in real numbers (see cli.py, which does
this after extracting totals from a Client View Table export).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(HERE, 'index.html')

_fonts = json.load(open(os.path.join(HERE, 'fonts', 'fonts_b64.json')))

_FONT_FACE_CSS = f"""
@font-face {{ font-family:'Plex Sans'; font-weight:400; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexSans-400']}) format('woff2'); }}
@font-face {{ font-family:'Plex Sans'; font-weight:500; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexSans-500']}) format('woff2'); }}
@font-face {{ font-family:'Plex Sans'; font-weight:600; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexSans-600']}) format('woff2'); }}
@font-face {{ font-family:'Plex Sans'; font-weight:700; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexSans-700']}) format('woff2'); }}
@font-face {{ font-family:'Plex Mono'; font-weight:400; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexMono-400']}) format('woff2'); }}
@font-face {{ font-family:'Plex Mono'; font-weight:500; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexMono-500']}) format('woff2'); }}
@font-face {{ font-family:'Plex Mono'; font-weight:700; font-style:normal; font-display:swap;
  src:url(data:font/woff2;base64,{_fonts['PlexMono-700']}) format('woff2'); }}
"""

_TEMPLATE = """<title>Webinar Funnel</title>
<style>
__FONTFACE__

:root{
  --ground:#F4F2EC;
  --dot:#00000012;
  --surface:#FFFFFF;
  --surface-2:#F6F4EF;
  --line:#E4E0D5;
  --ink:#1B2A33;
  --ink-muted:#5E6B72;
  --ink-faint:#8D9AA0;

  --navy:#1B3A4A;
  --navy-text:#FFFFFF;
  --deep-teal:#1D4A44;
  --mid-teal:#4E9C86;
  --bright-teal:#3FBF9B;
  --gray:#9EA6A8;
  --gray-text:#1B2A33;
  --mint:#BFF0D6;
  --mint-text:#154B39;
  --blue:#6E93B3;
  --gold:#D2A84A;
  --gold-text:#3B2E08;
  --red:#C2532E;

  --good:#1E8E5A;
  --vivid-green:#15A34A;
  --warn:#C2532E;
  --shadow: 0 1px 2px rgba(27,42,51,0.06), 0 8px 24px rgba(27,42,51,0.07);
}

*{box-sizing:border-box;}
body{
  margin:0;
  background:
    radial-gradient(var(--dot) 1.4px, transparent 1.4px) 0 0/16px 16px,
    var(--ground);
  color:var(--ink);
  font-family:'Plex Sans',system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;
}
.wrap{
  max-width:1180px;
  margin:0 auto;
  padding:40px 24px 80px;
  display:flex;
  flex-direction:column;
  gap:28px;
}

/* ---------- Header ---------- */
header{ text-align:center; }
.masthead{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(28px,3.4vw,40px);
  line-height:1.1;
  margin:0;
  letter-spacing:-0.01em;
  text-wrap:balance;
  cursor:pointer;
  transition:opacity .15s;
}
.masthead:hover{ opacity:0.8; }
.masthead:focus-visible{ outline:2px solid var(--mid-teal); outline-offset:6px; border-radius:4px; }
.source-note{
  margin:10px 0 0;
  font-family:'Plex Mono',monospace;
  font-size:12px;
  color:var(--ink-faint);
}

/* ---------- Progressive reveal (funnel inputs only) ---------- */
.reveal{ display:block; }
.wrap.collapsed .reveal{ display:none; }
.wrap.collapsed .funnel-grid{ grid-template-columns:1fr; }

/* ---------- Headline stat strip ---------- */
.stats{
  display:grid;
  grid-template-columns:repeat(auto-fit, minmax(160px, 1fr));
  gap:16px;
}
.stat{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:18px 20px;
  box-shadow:var(--shadow);
  text-align:center;
  display:flex;
  flex-direction:column;
  align-items:center;
  justify-content:center;
  gap:6px;
}
.stat-label{
  font-family:'Plex Mono',monospace;
  font-size:11px;
  letter-spacing:0.1em;
  text-transform:uppercase;
  color:var(--ink-muted);
  margin:0;
}
.stat-value{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(18px,2.2vw,26px);
  line-height:1.25;
  margin:0;
  font-variant-numeric:tabular-nums;
  overflow-wrap:break-word;
}
.stat.navy .stat-value{ color:var(--navy); }
.stat.green .stat-value{ color:var(--vivid-green); }

/* ---------- Layout ---------- */
.grid{
  display:grid;
  grid-template-columns:320px 1fr;
  gap:24px;
  align-items:start;
}
@media (max-width:900px){
  .grid{ grid-template-columns:1fr; }
}

/* ---------- Input panel ---------- */
.panel{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:22px;
  box-shadow:var(--shadow);
  display:flex;
  flex-direction:column;
  gap:18px;
  position:sticky;
  top:20px;
}
.panel h2{
  font-family:'Plex Mono',monospace;
  font-size:12px;
  letter-spacing:0.12em;
  text-transform:uppercase;
  color:var(--ink-faint);
  margin:0;
  padding-bottom:12px;
  border-bottom:1px solid var(--line);
}
.section-label{
  font-family:'Plex Mono',monospace;
  font-size:11px;
  letter-spacing:0.1em;
  text-transform:uppercase;
  color:var(--ink-faint);
  margin:4px 0 -6px;
}
.control{ display:flex; flex-direction:column; gap:6px; }
.control-label{
  font-size:14px;
  font-weight:500;
  color:var(--ink);
}
.input-wrap{
  display:flex;
  align-items:center;
  gap:6px;
  background:var(--surface-2);
  border:1px solid var(--line);
  border-radius:10px;
  padding:0 12px;
  transition:border-color .12s, box-shadow .12s;
}
.input-wrap:focus-within{
  border-color:var(--mid-teal);
  box-shadow:0 0 0 3px color-mix(in srgb, var(--mid-teal) 20%, transparent);
}
.input-affix{
  font-family:'Plex Mono',monospace;
  font-weight:600;
  font-size:15px;
  color:var(--ink-faint);
  white-space:nowrap;
}
.input-wrap input{
  flex:1;
  min-width:0;
  border:none;
  background:transparent;
  outline:none;
  font-family:'Plex Mono',monospace;
  font-weight:700;
  font-size:16px;
  color:var(--navy);
  padding:9px 0;
  font-variant-numeric:tabular-nums;
}
.input-wrap input[type=date]{ font-size:14px; }
.input-wrap.synced{ border-color:var(--mid-teal); }
.sync-tag{
  font-family:'Plex Mono',monospace;
  font-size:10.5px;
  letter-spacing:0.06em;
  text-transform:uppercase;
  color:var(--mid-teal);
}
.derived-row{
  display:flex;
  justify-content:space-between;
  align-items:baseline;
  font-family:'Plex Mono',monospace;
  font-size:12.5px;
  color:var(--ink-muted);
  padding:2px 2px 0;
}
.derived-row b{ color:var(--ink); font-weight:700; }
.check{
  display:flex;
  align-items:center;
  gap:6px;
  font-family:'Plex Mono',monospace;
  font-size:12px;
  padding:8px 10px;
  border-radius:8px;
  margin-top:2px;
}
.check.ok{ background:color-mix(in srgb, var(--good) 12%, transparent); color:var(--good); }
.check.bad{ background:color-mix(in srgb, var(--warn) 12%, transparent); color:var(--warn); }
.reset-link{
  align-self:flex-start;
  font-family:'Plex Mono',monospace;
  font-size:12px;
  color:var(--ink-faint);
  background:none;
  border:none;
  text-decoration:underline;
  cursor:pointer;
  padding:0;
}
.reset-link:hover{ color:var(--ink); }

/* ---------- Funnel card ---------- */
.funnel-card{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  box-shadow:var(--shadow);
  display:flex;
  overflow:hidden;
}
.date-rail{
  flex:0 0 56px;
  background:var(--navy);
  display:flex;
  align-items:center;
  justify-content:center;
}
.date-rail span{
  writing-mode:vertical-rl;
  transform:rotate(180deg);
  color:#fff;
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:16px;
  letter-spacing:0.02em;
  white-space:nowrap;
}
.funnel-body{
  flex:1;
  padding:36px clamp(16px,4vw,56px) 44px;
  display:flex;
  flex-direction:column;
  align-items:center;
}
.top-label{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(22px,2.8vw,30px);
  color:var(--navy);
  margin:0 0 18px;
  text-align:center;
}

.pill{
  display:flex;
  align-items:baseline;
  gap:14px;
  border-radius:999px;
  padding:14px 26px;
  color:#fff;
  white-space:nowrap;
}
.pill .pct{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:22px;
}
.pill .label{
  font-family:'Plex Sans',sans-serif;
  font-weight:600;
  font-size:16px;
}
.pill.small{ padding:12px 18px; flex-direction:column; align-items:center; gap:2px; text-align:center; }
.pill.small .pct{ font-size:19px; }
.pill.small .label{ font-size:12.5px; font-weight:500; }
.pill.final{ padding:16px 30px; }
.pill.final .label{ font-family:'Plex Mono',monospace; font-weight:700; font-size:24px; }

.pill.navy{ background:var(--navy); }
.pill.deep-teal{ background:var(--deep-teal); }
.pill.mid-teal{ background:var(--mid-teal); }
.pill.bright-teal{ background:var(--bright-teal); }
.pill.gray{ background:var(--gray); color:var(--gray-text); }
.pill.mint{ background:var(--mint); color:var(--mint-text); }
.pill.blue{ background:var(--blue); }
.pill.gold{ background:var(--gold); color:var(--gold-text); }
.pill.red{ background:var(--red); }

.chain{ display:flex; flex-direction:column; align-items:center; width:100%; max-width:520px; }
.connector{
  width:2px;
  height:22px;
  background:var(--ink-faint);
  position:relative;
}
.connector::after{
  content:'';
  position:absolute;
  bottom:0; left:50%;
  transform:translateX(-50%);
  border-left:5px solid transparent;
  border-right:5px solid transparent;
  border-top:6px solid var(--ink-faint);
}

.branch{ position:relative; padding-top:22px; width:100%; }
.branch::before{
  content:'';
  position:absolute;
  top:0;
  height:2px;
  background:var(--ink-faint);
}
.branch-2::before{ left:25%; right:25%; }
.branch-4::before{ left:12.5%; right:12.5%; }
.branch-row{ display:flex; width:100%; }
.branch-2 .branch-row{ justify-content:center; gap:24px; }
.branch-4 .branch-row{ justify-content:space-between; gap:12px; }
.branch-2 .branch-child{ flex:0 1 200px; }
.branch-4 .branch-child{ flex:1 1 0; min-width:0; }
.branch-child{
  position:relative;
  padding-top:20px;
  display:flex;
  flex-direction:column;
  align-items:center;
  gap:0;
}
.branch-child::before{
  content:'';
  position:absolute;
  top:0; left:50%;
  transform:translateX(-50%);
  width:2px;
  height:20px;
  background:var(--ink-faint);
}
.branch-child::after{
  content:'';
  position:absolute;
  top:20px; left:50%;
  transform:translateX(-50%);
  border-left:5px solid transparent;
  border-right:5px solid transparent;
  border-top:6px solid var(--ink-faint);
}
.won-column{ display:flex; flex-direction:column; align-items:center; gap:0; width:100%; }

/* ---------- Book of Business ---------- */
.book-section{
  display:flex;
  flex-direction:column;
  gap:20px;
  padding-top:8px;
}
.section-title{
  font-family:'Plex Sans',sans-serif;
  font-weight:700;
  font-size:clamp(20px,2.4vw,26px);
  margin:0;
}
.stat-caption{
  margin:0;
  font-size:11px;
  color:var(--ink-muted);
  line-height:1.4;
}
.disclosed-row{
  display:flex;
  justify-content:space-between;
  align-items:baseline;
  font-size:14px;
  padding:2px 0;
}
.disclosed-row span{ color:var(--ink-muted); }
.disclosed-row b{
  font-family:'Plex Mono',monospace;
  font-weight:700;
  color:var(--navy);
}
.chart-title{
  font-family:'Plex Mono',monospace;
  font-size:12px;
  letter-spacing:0.1em;
  text-transform:uppercase;
  color:var(--ink-muted);
}

/* ---------- Table ---------- */
.table-card{
  background:var(--surface);
  border:1px solid var(--line);
  border-radius:16px;
  padding:22px 24px;
  box-shadow:var(--shadow);
}
.table-scroll{ overflow-x:auto; margin-top:14px; }
table{
  width:100%;
  border-collapse:collapse;
  font-family:'Plex Mono',monospace;
  font-size:13px;
  min-width:640px;
}
thead th{
  text-align:center;
  font-weight:500;
  color:var(--ink-faint);
  text-transform:uppercase;
  font-size:10.5px;
  letter-spacing:0.06em;
  padding:0 10px 10px;
  border-bottom:1px solid var(--line);
  white-space:nowrap;
}
tbody td{
  text-align:center;
  padding:9px 10px;
  border-bottom:1px solid var(--line);
  font-variant-numeric:tabular-nums;
  white-space:nowrap;
}
tbody td:first-child{ font-family:'Plex Sans',sans-serif; font-weight:500; color:var(--ink); }
tbody tr:last-child td{ border-bottom:none; }
tbody tr:hover td{ background:var(--surface-2); }
</style>

<div class="wrap collapsed" id="app">

  <header>
    <h1 class="masthead" id="revealTrigger" role="button" tabindex="0" aria-expanded="false">Webinar Funnel</h1>
    __SOURCE_NOTE__
  </header>

  <div class="stats">
    <div class="stat navy">
      <p class="stat-label">Total Won</p>
      <p class="stat-value" id="statRevenue">$__ACCOUNT_SIZE__</p>
    </div>
    <div class="stat navy">
      <p class="stat-label">New Accounts</p>
      <p class="stat-value" id="statWon">__WON__</p>
    </div>
    <div class="stat navy">
      <p class="stat-label">Avg Acct Size</p>
      <p class="stat-value" id="statAvgAccount">$__AVG_ACCOUNT__</p>
    </div>
    <div class="stat green">
      <p class="stat-label">Close Rate</p>
      <p class="stat-value" id="statCloseRate">__PCT_WON__%</p>
    </div>
  </div>

  <div class="grid funnel-grid">

    <div class="panel reveal">
      <h2>Funnel Inputs</h2>

      <div class="control">
        <label class="control-label" for="date">As of date</label>
        <div class="input-wrap">
          <input type="date" id="date" value="__DATE__">
        </div>
      </div>

      <p class="section-label">Top of Funnel</p>

      <div class="control">
        <label class="control-label" for="invitesSent">Invites sent</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="invitesSent" value="__INVITES_SENT__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="emailsOpened">Emails opened</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="emailsOpened" value="__EMAILS_OPENED__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="registered">Registered</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="registered" value="__REGISTERED__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="attended">Attended</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="attended" value="__ATTENDED__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="booked">Booked a call</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="booked" value="__BOOKED__"></div>
      </div>

      <p class="section-label">Booked Calls</p>

      <div class="control">
        <label class="control-label" for="noShow">No show</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="noShow" value="__NO_SHOW__"></div>
      </div>
      <div class="derived-row"><span>Showed (auto)</span><b id="derivedShowed">__SHOWED__</b></div>

      <p class="section-label">Call Outcomes</p>

      <div class="control">
        <label class="control-label" for="won">Won<span class="sync-tag">__WON_SYNC_TAG__</span></label>
        <div class="input-wrap __WON_SYNC_CLASS__"><input type="text" inputmode="numeric" id="won" value="__WON__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="active">Active</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="active" value="__ACTIVE__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="goneCold">Gone cold</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="goneCold" value="__GONE_COLD__"></div>
      </div>
      <div class="control">
        <label class="control-label" for="declined">Declined / DQ</label>
        <div class="input-wrap"><input type="text" inputmode="numeric" id="declined" value="__DECLINED__"></div>
      </div>
      <div class="check" id="outcomeCheck">accounted for</div>

      <p class="section-label">Revenue</p>

      <div class="control">
        <label class="control-label" for="accountSize">Total account size won<span class="sync-tag">__ACCOUNT_SYNC_TAG__</span></label>
        <div class="input-wrap __ACCOUNT_SYNC_CLASS__">
          <span class="input-affix">$</span>
          <input type="text" inputmode="numeric" id="accountSize" value="__ACCOUNT_SIZE__">
        </div>
      </div>

      <button class="reset-link" id="resetBtn">Reset to last-loaded numbers</button>
    </div>

    <div class="funnel-card">
      <div class="date-rail"><span id="dateLabel">as of __DATE_LABEL__</span></div>
      <div class="funnel-body">
        <p class="top-label" id="topLabel">__INVITES_SENT__ Invites Sent</p>
        <div class="chain">
          <div class="pill navy" id="pillOpened"><span class="pct">__PCT_OPENED__%</span><span class="label">__EMAILS_OPENED__ | Emails Opened</span></div>
          <div class="connector"></div>
          <div class="pill deep-teal" id="pillRegistered"><span class="pct">__PCT_REGISTERED__%</span><span class="label">__REGISTERED__ | Registered</span></div>
          <div class="connector"></div>
          <div class="pill mid-teal" id="pillAttended"><span class="pct">__PCT_ATTENDED__%</span><span class="label">__ATTENDED__ | Attended</span></div>
          <div class="connector"></div>
          <div class="pill bright-teal" id="pillBooked"><span class="pct">__PCT_BOOKED__%</span><span class="label">__BOOKED__ | Booked</span></div>
        </div>

        <div class="branch branch-2">
          <div class="branch-row">
            <div class="branch-child">
              <div class="pill small gray" id="pillNoShow"><span class="pct">__PCT_NO_SHOW__%</span><span class="label">__NO_SHOW__ | No Show</span></div>
            </div>
            <div class="branch-child">
              <div class="pill small mint" id="pillShowed"><span class="pct">__PCT_SHOWED__%</span><span class="label">__SHOWED__ | Showed</span></div>

              <div class="branch branch-4" style="margin-top:20px;">
                <div class="branch-row">
                  <div class="branch-child">
                    <div class="won-column">
                      <div class="pill small mid-teal" id="pillWon"><span class="pct">__PCT_WON__%</span><span class="label">__WON__ | Won</span></div>
                      <div class="connector"></div>
                      <div class="pill navy final" id="pillFinal"><span class="label">$__ACCOUNT_SIZE__</span></div>
                    </div>
                  </div>
                  <div class="branch-child">
                    <div class="pill small blue" id="pillActive"><span class="pct">__PCT_ACTIVE__%</span><span class="label">__ACTIVE__ | Active</span></div>
                  </div>
                  <div class="branch-child">
                    <div class="pill small gold" id="pillGoneCold"><span class="pct">__PCT_GONE_COLD__%</span><span class="label">__GONE_COLD__ | Gone Cold</span></div>
                  </div>
                  <div class="branch-child">
                    <div class="pill small red" id="pillDeclined"><span class="pct">__PCT_DECLINED__%</span><span class="label">__DECLINED__ | Declined/DQ</span></div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

      </div>
    </div>

  </div>

  <div class="book-section">
    <h2 class="section-title">Webinar Book of Business</h2>

    <div class="stats">
      <div class="stat navy">
        <p class="stat-label">Webinar Revenue</p>
        <p class="stat-value" id="statWebinarRevenue">__REVENUE_LTM__</p>
      </div>
      <div class="stat navy">
        <p class="stat-label">Avg Client Age</p>
        <p class="stat-value" id="statAvgAge">__AVG_AGE__</p>
      </div>
      <div class="stat navy">
        <p class="stat-label">Future IAP Rollovers</p>
        <p class="stat-value" id="statRolloverPotential">$__ROLLOVER_POTENTIAL__</p>
        <p class="stat-caption" id="statRolloverCaption">__CLIENT_COUNT__ clients &times; $__ROLLOVER_PER_CLIENT__, phased in as each turns __RETIREMENT_AGE__</p>
      </div>
    </div>

    <div class="grid">
      <div class="panel" style="position:static;">
        <h2>Growth Assumptions</h2>
        <div class="disclosed-row"><span>Market growth</span><b>__MARKET_GROWTH__%/yr</b></div>
        <div class="disclosed-row"><span>Retirement age</span><b>__RETIREMENT_AGE__</b></div>
        <div class="control">
          <label class="control-label" for="newAssetsPerYear">New assets added annually from webinar</label>
          <div class="input-wrap"><span class="input-affix">$</span><input type="text" inputmode="numeric" id="newAssetsPerYear" value="__NEW_ASSETS_PER_YEAR__"></div>
        </div>
        <div class="control">
          <label class="control-label" for="rolloverAmount">Rollover per client at retirement</label>
          <div class="input-wrap"><span class="input-affix">$</span><input type="text" inputmode="numeric" id="rolloverAmount" value="__ROLLOVER_PER_CLIENT__"></div>
        </div>
        <div class="control">
          <label class="control-label" for="projectionYears">Years to project</label>
          <div class="input-wrap"><input type="text" inputmode="numeric" id="projectionYears" value="10"></div>
        </div>
      </div>

      <div class="table-card">
        <span class="chart-title">Projected</span>
        <div class="table-scroll">
          <table>
            <thead>
              <tr>
                <th>Year</th>
                <th>Market Growth</th>
                <th>New Assets</th>
                <th>IAP Rollovers</th>
                <th>AUM</th>
                <th>Revenue</th>
              </tr>
            </thead>
            <tbody id="bookTbody"></tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
const DEFAULTS = __DEFAULTS_JSON__;

const els = {
  date: document.getElementById('date'),
  invitesSent: document.getElementById('invitesSent'),
  emailsOpened: document.getElementById('emailsOpened'),
  registered: document.getElementById('registered'),
  attended: document.getElementById('attended'),
  booked: document.getElementById('booked'),
  noShow: document.getElementById('noShow'),
  won: document.getElementById('won'),
  active: document.getElementById('active'),
  goneCold: document.getElementById('goneCold'),
  declined: document.getElementById('declined'),
  accountSize: document.getElementById('accountSize'),
};

const cleanNumber = (str) => {
  if(str == null) return 0;
  const n = parseFloat(String(str).replace(/[^0-9.-]/g, ''));
  return isNaN(n) ? 0 : n;
};
const fmtInt = (n) => Math.round(n).toLocaleString('en-US');
const fmtMoney = (n) => '$' + Math.round(n).toLocaleString('en-US');
const pct = (n, d) => d > 0 ? Math.round((n / d) * 100) : 0;
const pctLabel = (n, d) => d > 0 ? pct(n, d) + '%' : '—';

const fieldFormatters = {
  invitesSent: fmtInt, emailsOpened: fmtInt, registered: fmtInt, attended: fmtInt,
  booked: fmtInt, noShow: fmtInt, won: fmtInt, active: fmtInt, goneCold: fmtInt,
  declined: fmtInt, accountSize: fmtInt,
};

function setPill(id, pctText, countText, labelText){
  const el = document.getElementById(id);
  el.querySelector('.pct').textContent = pctText;
  el.querySelector('.label').textContent = `${countText} | ${labelText}`;
}

function render(){
  const invitesSent = Math.max(0, cleanNumber(els.invitesSent.value));
  const emailsOpened = Math.max(0, cleanNumber(els.emailsOpened.value));
  const registered = Math.max(0, cleanNumber(els.registered.value));
  const attended = Math.max(0, cleanNumber(els.attended.value));
  const booked = Math.max(0, cleanNumber(els.booked.value));
  const noShow = Math.max(0, cleanNumber(els.noShow.value));
  const won = Math.max(0, cleanNumber(els.won.value));
  const active = Math.max(0, cleanNumber(els.active.value));
  const goneCold = Math.max(0, cleanNumber(els.goneCold.value));
  const declined = Math.max(0, cleanNumber(els.declined.value));
  const accountSize = Math.max(0, cleanNumber(els.accountSize.value));

  const showed = Math.max(0, booked - noShow);

  document.getElementById('topLabel').textContent = `${fmtInt(invitesSent)} Invites Sent`;

  setPill('pillOpened', pctLabel(emailsOpened, invitesSent), fmtInt(emailsOpened), 'Emails Opened');
  setPill('pillRegistered', pctLabel(registered, emailsOpened), fmtInt(registered), 'Registered');
  setPill('pillAttended', pctLabel(attended, registered), fmtInt(attended), 'Attended');
  setPill('pillBooked', pctLabel(booked, attended), fmtInt(booked), 'Booked');

  setPill('pillNoShow', pctLabel(noShow, booked), fmtInt(noShow), 'No Show');
  setPill('pillShowed', pctLabel(showed, booked), fmtInt(showed), 'Showed');
  document.getElementById('derivedShowed').textContent = fmtInt(showed);

  setPill('pillWon', pctLabel(won, showed), fmtInt(won), 'Won');
  setPill('pillActive', pctLabel(active, showed), fmtInt(active), 'Active');
  setPill('pillGoneCold', pctLabel(goneCold, showed), fmtInt(goneCold), 'Gone Cold');
  setPill('pillDeclined', pctLabel(declined, showed), fmtInt(declined), 'Declined/DQ');

  document.getElementById('pillFinal').querySelector('.label').textContent = fmtMoney(accountSize);

  const accountedFor = won + active + goneCold + declined;
  const checkEl = document.getElementById('outcomeCheck');
  if(accountedFor === showed){
    checkEl.className = 'check ok';
    checkEl.textContent = `✓ all ${fmtInt(showed)} showed accounted for`;
  } else {
    checkEl.className = 'check bad';
    const diff = showed - accountedFor;
    checkEl.textContent = diff > 0
      ? `⚠ ${fmtInt(diff)} showed not yet tagged`
      : `⚠ ${fmtInt(-diff)} more tagged than showed`;
  }

  document.getElementById('statRevenue').textContent = fmtMoney(accountSize);
  document.getElementById('statWon').textContent = fmtInt(won);
  document.getElementById('statAvgAccount').textContent = won > 0 ? fmtMoney(accountSize / won) : '—';
  document.getElementById('statCloseRate').textContent = pctLabel(won, showed);

  renderBook();
}

/* ---------- Book of Business projection ---------- */
const bookEls = {
  newAssetsPerYear: document.getElementById('newAssetsPerYear'),
  rolloverAmount: document.getElementById('rolloverAmount'),
  projectionYears: document.getElementById('projectionYears'),
};
const MARKET_GROWTH_PCT = DEFAULTS.marketGrowthPct;
const RETIREMENT_AGE = DEFAULTS.retirementAge;
const YIELD_RATE = (DEFAULTS.totalRevenueLtm != null && DEFAULTS.accountSizeAtSync > 0)
  ? DEFAULTS.totalRevenueLtm / DEFAULTS.accountSizeAtSync
  : null;
const AVG_NEW_CLIENT_ACCOUNT_SIZE = DEFAULTS.clientAges.length > 0
  ? DEFAULTS.accountSizeAtSync / DEFAULTS.clientAges.length
  : 0;
const AVG_NEW_CLIENT_AGE = DEFAULTS.avgClientAge;
const YEARS_TO_RETIREMENT_FOR_NEW_CLIENTS = AVG_NEW_CLIENT_AGE != null
  ? Math.max(0, Math.round(RETIREMENT_AGE - AVG_NEW_CLIENT_AGE))
  : null;
function computeProjection(){
  const baseValue = Math.max(0, cleanNumber(els.accountSize.value));
  const growth = MARKET_GROWTH_PCT / 100;
  const newAssets = Math.max(0, cleanNumber(bookEls.newAssetsPerYear.value));
  const rollover = Math.max(0, cleanNumber(bookEls.rolloverAmount.value));
  const totalRows = Math.max(1, Math.round(cleanNumber(bookEls.projectionYears.value)) || 1);

  // schedule[k] = total rollover $ landing in the period where k full years
  // have elapsed since today. Clients already at/past retirement age all
  // land in the same k=0 bucket, which would otherwise dump their entire
  // rollover into a single year (Year 2) — unrealistic, since in practice
  // some have already rolled over or will delay past exactly age 60. So for
  // that bucket only, assume half still roll over, spread evenly across
  // years 2-6 instead of landing all at once.
  const ALREADY_ELIGIBLE_INCLUSION_RATE = 0.5;
  const ALREADY_ELIGIBLE_SPREAD_YEARS = 5; // years 2-6

  const schedule = {};
  DEFAULTS.clientAges.forEach(age => {
    const yrs = Math.max(0, Math.round(RETIREMENT_AGE - age));
    if(yrs === 0){
      // Schedule keys 0..N-1 land at Years 2..(N+1) via the schedule[period-1]
      // lookup below, so this spreads across Years 2-6.
      const perYear = (rollover * ALREADY_ELIGIBLE_INCLUSION_RATE) / ALREADY_ELIGIBLE_SPREAD_YEARS;
      for(let p = 0; p < ALREADY_ELIGIBLE_SPREAD_YEARS; p++){
        schedule[p] = (schedule[p] || 0) + perYear;
      }
    } else {
      schedule[yrs] = (schedule[yrs] || 0) + rollover;
    }
  });

  // New assets added each year represent hypothetical new webinar clients,
  // assumed to look like the average existing one (avg account size, avg
  // age). Each such cohort gets its own future rollover, landing however
  // many years after ITS acquisition year as today's average client is from
  // retirement — so a cohort added in Year 3 retires around Year 3 + Y.
  if(AVG_NEW_CLIENT_ACCOUNT_SIZE > 0 && YEARS_TO_RETIREMENT_FOR_NEW_CLIENTS != null){
    const hypotheticalClientsPerYear = newAssets / AVG_NEW_CLIENT_ACCOUNT_SIZE;
    const rolloverPerCohort = hypotheticalClientsPerYear * rollover;
    for(let period = 1; period <= totalRows - 1; period++){
      const landingKey = period + YEARS_TO_RETIREMENT_FOR_NEW_CLIENTS - 1;
      schedule[landingKey] = (schedule[landingKey] || 0) + rolloverPerCohort;
    }
  }

  let aum = baseValue;
  const rows = [{
    year: 1, marketGrowth: null, newAssets: null, rollover: null,
    aum, revenue: YIELD_RATE != null ? aum * YIELD_RATE : null,
  }];
  for(let period = 1; period <= totalRows - 1; period++){
    const marketGrowthAmt = aum * growth;
    const rolloverAmt = schedule[period - 1] || 0;
    aum = aum + marketGrowthAmt + newAssets + rolloverAmt;
    rows.push({
      year: period + 1, marketGrowth: marketGrowthAmt, newAssets, rollover: rolloverAmt,
      aum, revenue: YIELD_RATE != null ? aum * YIELD_RATE : null,
    });
  }
  return rows;
}

function renderBook(){
  const rows = computeProjection();

  document.getElementById('statWebinarRevenue').textContent = DEFAULTS.totalRevenueLtm != null ? fmtMoney(DEFAULTS.totalRevenueLtm) : '—';
  document.getElementById('statAvgAge').textContent = DEFAULTS.avgClientAge != null ? Math.round(DEFAULTS.avgClientAge) : '—';

  const rolloverAmt = Math.max(0, cleanNumber(bookEls.rolloverAmount.value));
  const currentClientsTotal = DEFAULTS.clientAges.length * rolloverAmt;
  document.getElementById('statRolloverPotential').textContent = fmtMoney(currentClientsTotal);
  document.getElementById('statRolloverCaption').textContent =
    `${fmtInt(DEFAULTS.clientAges.length)} clients × ${fmtMoney(rolloverAmt)}, phased in as each turns ${RETIREMENT_AGE}`;

  const tbody = document.getElementById('bookTbody');
  tbody.innerHTML = '';
  rows.forEach(r => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>Year ${r.year}</td>
      <td>${r.marketGrowth != null ? fmtMoney(r.marketGrowth) : '—'}</td>
      <td>${r.newAssets != null ? fmtMoney(r.newAssets) : '—'}</td>
      <td>${r.rollover != null ? fmtMoney(r.rollover) : '—'}</td>
      <td>${fmtMoney(r.aum)}</td>
      <td>${r.revenue != null ? fmtMoney(r.revenue) : '—'}</td>
    `;
    tbody.appendChild(tr);
  });
}

Object.values(bookEls).forEach(el => el.addEventListener('input', renderBook));

Object.entries(els).forEach(([key, el]) => {
  el.addEventListener('input', render);
  if(fieldFormatters[key]){
    el.addEventListener('blur', () => {
      el.value = fieldFormatters[key](cleanNumber(el.value));
      render();
    });
    el.addEventListener('keydown', (e) => { if(e.key === 'Enter') el.blur(); });
  }
});

document.getElementById('resetBtn').addEventListener('click', () => {
  els.date.value = DEFAULTS.date;
  els.invitesSent.value = DEFAULTS.invitesSent;
  els.emailsOpened.value = DEFAULTS.emailsOpened;
  els.registered.value = DEFAULTS.registered;
  els.attended.value = DEFAULTS.attended;
  els.booked.value = DEFAULTS.booked;
  els.noShow.value = DEFAULTS.noShow;
  els.won.value = DEFAULTS.won;
  els.active.value = DEFAULTS.active;
  els.goneCold.value = DEFAULTS.goneCold;
  els.declined.value = DEFAULTS.declined;
  els.accountSize.value = DEFAULTS.accountSize;
  render();
});

const app = document.getElementById('app');
const revealTrigger = document.getElementById('revealTrigger');
revealTrigger.addEventListener('click', () => {
  const nowCollapsed = app.classList.toggle('collapsed');
  revealTrigger.setAttribute('aria-expanded', String(!nowCollapsed));
});
revealTrigger.addEventListener('keydown', (e) => {
  if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); revealTrigger.click(); }
});

render();
</script>
"""


def render(
    *,
    out_path=None,
    date="2026-06-13",
    invites_sent=28773,
    emails_opened=25033,
    registered=893,
    attended=617,
    booked=141,
    no_show=20,
    won=51,
    active=27,
    gone_cold=28,
    declined=15,
    account_size=125605,
    source_note=None,
    won_synced=False,
    account_size_synced=False,
    webinar_codes=("EJ0", "EJ1", "OG2"),
    total_revenue_ltm=None,
    avg_client_age=None,
    clients_with_known_age=0,
    clients_missing_age=0,
    client_ages=(),
    default_market_growth_pct=6.0,
    default_rollover_per_client=150000,
    default_retirement_age=60,
    new_assets_per_year=2000000,
    sync_date=None,
):
    """Render the tracker HTML with the given numbers baked in as defaults.

    Returns the Path written to. `source_note`, if given, is shown under the
    title (e.g. "Won & account size synced from Client View Table.xlsx, run 2026-08-09").
    `won_synced` / `account_size_synced` mark those two fields with a small
    "synced" tag + highlighted border so it's obvious which numbers came from
    real client data vs. manual entry.

    Market growth rate and retirement age are disclosed as fixed assumptions
    (not editable in the browser) — set them here at build time instead.
    `client_ages` drives the Book of Business retirement-rollover projection
    client-side: ship one age per webinar client (missing ages already
    imputed by extract.py) so the projection recomputes live as rollover
    amount / new-assets-per-year / years-to-project are edited.
    """
    showed = max(0, booked - no_show)

    def fmt(n):
        return f"{round(n):,}"

    def p(n, d):
        return str(round((n / d) * 100)) if d > 0 else "0"

    y, m, d = date.split("-")
    date_label = f"{int(m)}/{int(d)}/{y[2:]}"

    # The date-rail on the funnel diagram always shows when the data was
    # last synced from the xlsx, not the editable "as of date" input.
    if sync_date:
        sy, sm, sd = sync_date.split("-")
        sync_date_label = f"{int(sm)}/{int(sd)}/{sy[2:]}"
    else:
        sync_date_label = date_label

    defaults_json = json.dumps({
        "date": date,
        "invitesSent": fmt(invites_sent),
        "emailsOpened": fmt(emails_opened),
        "registered": fmt(registered),
        "attended": fmt(attended),
        "booked": fmt(booked),
        "noShow": fmt(no_show),
        "won": fmt(won),
        "active": fmt(active),
        "goneCold": fmt(gone_cold),
        "declined": fmt(declined),
        "accountSize": fmt(account_size),
        "totalRevenueLtm": total_revenue_ltm,
        "avgClientAge": avg_client_age,
        "clientAges": list(client_ages),
        "marketGrowthPct": default_market_growth_pct,
        "retirementAge": default_retirement_age,
        "accountSizeAtSync": account_size,
    })

    replacements = {
        "__FONTFACE__": _FONT_FACE_CSS,
        "__SOURCE_NOTE__": f'<p class="source-note">{source_note}</p>' if source_note else "",
        "__DATE__": date,
        "__DATE_LABEL__": sync_date_label,
        "__INVITES_SENT__": fmt(invites_sent),
        "__EMAILS_OPENED__": fmt(emails_opened),
        "__REGISTERED__": fmt(registered),
        "__ATTENDED__": fmt(attended),
        "__BOOKED__": fmt(booked),
        "__NO_SHOW__": fmt(no_show),
        "__SHOWED__": fmt(showed),
        "__WON__": fmt(won),
        "__ACTIVE__": fmt(active),
        "__GONE_COLD__": fmt(gone_cold),
        "__DECLINED__": fmt(declined),
        "__ACCOUNT_SIZE__": fmt(account_size),
        "__AVG_ACCOUNT__": fmt(account_size / won) if won > 0 else "0",
        "__PCT_OPENED__": p(emails_opened, invites_sent),
        "__PCT_REGISTERED__": p(registered, emails_opened),
        "__PCT_ATTENDED__": p(attended, registered),
        "__PCT_BOOKED__": p(booked, attended),
        "__PCT_NO_SHOW__": p(no_show, booked),
        "__PCT_SHOWED__": p(showed, booked),
        "__PCT_WON__": p(won, showed),
        "__PCT_ACTIVE__": p(active, showed),
        "__PCT_GONE_COLD__": p(gone_cold, showed),
        "__PCT_DECLINED__": p(declined, showed),
        "__WON_SYNC_TAG__": " synced" if won_synced else "",
        "__WON_SYNC_CLASS__": "synced" if won_synced else "",
        "__ACCOUNT_SYNC_TAG__": " synced" if account_size_synced else "",
        "__ACCOUNT_SYNC_CLASS__": "synced" if account_size_synced else "",
        "__DEFAULTS_JSON__": defaults_json,
        "__REVENUE_LTM__": ("$" + fmt(total_revenue_ltm)) if total_revenue_ltm is not None else "—",
        "__AVG_AGE__": str(round(avg_client_age)) if avg_client_age is not None else "—",
        "__ROLLOVER_POTENTIAL__": fmt(len(client_ages) * default_rollover_per_client),
        "__MARKET_GROWTH__": str(default_market_growth_pct),
        "__ROLLOVER_PER_CLIENT__": fmt(default_rollover_per_client),
        "__RETIREMENT_AGE__": str(default_retirement_age),
        "__NEW_ASSETS_PER_YEAR__": fmt(new_assets_per_year),
        "__CLIENT_COUNT__": str(len(client_ages)),
    }

    html = _TEMPLATE
    for key, value in replacements.items():
        html = html.replace(key, value)

    out_path = out_path or DEFAULT_OUT
    with open(out_path, "w") as f:
        f.write(html)
    return out_path


if __name__ == "__main__":
    path = render()
    print("wrote", path)
