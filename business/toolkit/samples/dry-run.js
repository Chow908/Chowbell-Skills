(function(){if(!document.getElementById("dry-run"))return;
{
const $=i=>document.getElementById('dr-'+i);
const F=['scenario','company','industry','role','dept','serve','week','pain','handoff','tools','rules','never','goal','existing'];

const PRESETS=[
 {name:'Accounts payable',sub:'Finance · distributor',d:{scenario:'AP specialist at a distributor',tool:'Microsoft 365 Copilot',company:'Prairie Valley Supply',industry:'Wholesale building-supply distributor, about 120 staff, three branches',role:'Accounts payable specialist',dept:'Finance',serve:'Vendors and the controller. Produces paid, coded invoices, vendor statements reconciled, and the weekly payment run.',week:'Daily: key 40-60 vendor invoices into NetSuite, match to POs and receipts, answer vendor emails about payment status. Weekly: build the Thursday payment run for controller approval; chase branch managers for missing receipts. Monthly: reconcile top 20 vendor statements, accrual list for month-end close, 1099 vendor updates.',pain:'Chasing receipts from branches takes hours each week. Vendor "where is my payment" emails. Price mismatches between PO and invoice go wrong most often.',handoff:'Hands the payment run to the controller for approval. Waits on branch managers for receipts and on purchasing for PO corrections.',tools:'Outlook, Teams, NetSuite, Excel, a shared AP inbox, scanned invoices in SharePoint',rules:'AP procedures in a Word doc on a shared drive last updated two years ago; approval limits in an email from the CFO.',ctx:'Partly',never:'Releasing or scheduling payments, changing vendor bank details, emailing vendors about disputes without review.',goal:'Payment-status emails answered from a draft in minutes, and a weekly list of missing receipts that goes out on its own for review.',existing:'Copilot in Outlook for summaries only.'}},
 {name:'Sales account manager',sub:'Sales · HVAC services',d:{scenario:'Account manager at an HVAC services firm',tool:'Claude',company:'Northline Mechanical',industry:'Commercial HVAC service and installation, about 60 staff',role:'Account manager',dept:'Sales',serve:'Property managers and facility directors. Produces quotes, service agreement renewals and follow-ups after site visits.',week:'Daily: return calls and emails, log activity in HubSpot, two or three site visits. Weekly: build 5-8 quotes in Excel from technician notes, pipeline review with the sales manager on Monday. Monthly: renewal list for agreements expiring in 90 days, forecast update.',pain:'Turning technician notes into a clean quote takes too long. Follow-ups after site visits slip. Renewals get noticed late.',handoff:'Waits on technicians for scope notes and on the service manager for labor estimates. Sales manager approves any discount over 10%.',tools:'Gmail, Google Chat, HubSpot, Excel quote template, Google Drive',rules:'Pricing sheet and quote template in Google Drive; brand guide is a PDF from the marketing agency.',ctx:'No',never:'Sending a quote or price to a customer, changing pricing, promising dates the service manager hasn\u2019t confirmed.',goal:'Quotes drafted the same day as the site visit, and no renewal noticed less than 60 days out.',existing:'None.'}},
 {name:'HR generalist',sub:'HR · clinic network',d:{scenario:'HR generalist at a nonprofit clinic network',tool:'Microsoft 365 Copilot',company:'Riverbend Community Clinics',industry:'Nonprofit community health clinics, about 300 staff across five sites',role:'HR generalist',dept:'HR and people',serve:'Hiring managers, new hires and current staff. Produces job posts, interview schedules, onboarding packets and policy answers.',week:'Daily: answer staff policy questions in Teams and email, schedule interviews. Weekly: post 3-5 openings, onboarding packets for new starts, interview notes collected for hiring managers. Monthly: headcount report, policy acknowledgment tracking.',pain:'The same policy questions every week. Collecting interview feedback from managers. Onboarding packets built by hand each time.',handoff:'Hiring managers approve job posts and offers. Waits on managers for interview feedback and on IT for new-hire accounts.',tools:'Outlook, Teams, Paycom, Word templates, SharePoint',rules:'Employee handbook on SharePoint (current), job description templates in a personal OneDrive folder.',ctx:'No',never:'Anything about pay, discipline, medical leave or a specific employee\u2019s record; sending offers; changing the handbook.',goal:'Common policy questions answered from the handbook in a draft, and onboarding packets assembled from one checklist.',existing:'None.'}},
 {name:'Operations leader',sub:'Leaders · law firm',d:{scenario:'Operations manager at a small law firm',tool:'Claude',company:'Hollis and Grant LLP',industry:'Law firm, about 40 staff, one office',role:'Director of operations',dept:'Leaders and managers',serve:'The managing partner and staff. Produces vendor decisions, the weekly operations update, and staffing plans.',week:'Daily: sort a full inbox and calendar, approve small purchases, handle facilities and IT escalations. Weekly: operations update to partners on Friday, one-on-ones with three direct reports. Monthly: vendor renewals, budget check against actuals.',pain:'Inbox triage every morning. Partners ask for decisions before the options are written down. Chasing updates for the Friday report.',handoff:'Managing partner approves spend over $5,000. Waits on the office manager, IT vendor and billing lead for updates.',tools:'Outlook, Teams, NetDocuments, Excel, a practice-management system',rules:'Firm policies in NetDocuments; vendor contracts in a shared folder; no written SOPs for operations.',ctx:'No',never:'Anything touching client matters or privileged documents; signing or renewing contracts; messages to partners sent without review.',goal:'A daily briefing ready at 8 a.m. and a Friday update built from what people already wrote.',existing:'Uses Claude for drafting emails; no skills installed.'}},
 {name:'Blank',sub:'Start from scratch',d:{}}
];

const KEY='bk-dryrun-saved-v1';
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){return[]}};
const store=a=>{try{localStorage.setItem(KEY,JSON.stringify(a))}catch(e){}};

const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const get=()=>{const o={};F.forEach(k=>o[k]=$(k).value.trim());o.tool=$('tool').value;o.ctx=document.querySelector('#dry-run input[name=ctx]:checked').value;return o};
function set(d){F.forEach(k=>$(k).value=d[k]||'');$('tool').value=d.tool||'Claude';const c={No:'ctx-no',Partly:'ctx-part',Yes:'ctx-yes'}[d.ctx||'No'];$(c).checked=true;render()}

function build(hl){
 const o=get(),mode=document.querySelector('#dry-run input[name=mode]:checked').value;
 const v=(x,b)=>x?(hl?esc(x):x):(hl?'<mark>'+b+'</mark>':b);
 const ctxTxt={No:'None yet. There are no company or department context folders.',Partly:'Some shared files exist but are not organized into company and department folders.',Yes:'Yes. A company folder and a department folder are set up.'}[o.ctx];
 const L=[];
 L.push('DRY RUN \u2014 Business kit setup for a made-up client');
 L.push('');
 L.push('This is a test. Do not open my mail, calendar, chats, files or any connected app, and do not ask for access. The only thing you may read is the public skills list and the files it links to:');
 L.push('- GitHub (preferred): https://raw.githubusercontent.com/Chow908/Business-Kits/main/start.txt');
 L.push('- Website: https://businessops.chowbellgames.com/packs/start.txt');
 L.push('Use the GitHub copy; if it doesn\u2019t open, use the website copy. Tell me which copy and version you used, and whether you read the full text or only a summary. Open the linked interview and skill files from the same source when a step needs them.');
 L.push('');
 L.push('You are setting up the kit for the person below. Everything about them comes from this profile. Don\u2019t invent facts about their company or team; where the profile is silent, say what you assumed.');
 L.push('');
 L.push('CLIENT PROFILE'+(o.scenario?' \u2014 '+(hl?esc(o.scenario):o.scenario):''));
 L.push('- Company: '+v(o.company,'not given'));
 L.push('- Industry and size: '+v(o.industry,'not given'));
 L.push('- Role: '+v(o.role,'not given'));
 L.push('- Department or team: '+v(o.dept,'not given'));
 L.push('- Who they serve and what they produce: '+v(o.serve,'not given'));
 L.push('- A normal week: '+v(o.week,'not given'));
 L.push('- Time sinks and pain points: '+v(o.pain,'not given'));
 L.push('- Handoffs and approvals: '+v(o.handoff,'not given'));
 L.push('- Tools: '+v(o.tools,'not given'));
 L.push('- Where rules, SOPs, templates and brand files live: '+v(o.rules,'not given'));
 L.push('- Shared context folders: '+ctxTxt);
 L.push('- Never without a person: '+v(o.never,'not given'));
 L.push('- Success in 30 days: '+v(o.goal,'not given'));
 L.push('- Skills or AI helpers they already have: '+v(o.existing,'none listed'));
 L.push('- AI tool they use: '+o.tool);
 L.push('');
 L.push('HOW TO RUN IT');
 if(mode==='auto'){
  L.push('Run all seven setup steps in one reply. Answer each interview question from the profile, and mark every answer you had to assume with (assumed).');
 }else{
  L.push('Run the interview one question at a time and wait for my answer. I will answer as this person. Under each question give two or three likely answers based on the profile, plus Something else. Ask a follow-up when an answer is vague or names a task without saying how often. Skip any question the profile already answers and tell me what you took from it.');
 }
 L.push('');
 L.push('1. Look before you ask. Say what access you would ask for in a real run and which shared folders you would read. Read nothing private.');
 L.push('2. Interview. Cover: role and team; who they serve and what they produce; last week (daily, weekly, monthly); biggest time sinks, dreaded tasks and what goes wrong; handoffs, waits and approvals; tools and where rules live; what must never happen without a person; what is different in 30 days.');
 L.push('3. Map the work. List every repeated task, one line each, with the skill that helps'+($('opt-fixes').checked?' from any pack that matches the work':'')+'. Mark tasks no skill covers as a gap. Show the map before recommending.');
 L.push('4. Recommend in three groups: Start this week (3 skills), Add next (3 to 6), Good to have. Choose 8 to 15 skills in total, one line each on which task it helps.'+($('opt-fixes').checked?' Don\u2019t recommend a skill that duplicates one they already have; name the one they have instead.':''));
 L.push('5. Draft their me.md: role, work, tools, who approves their work, what is off limits. Say where they should save it: somewhere only they can open, such as a private OneDrive folder, and remind them to check its sharing.'+(o.ctx!=='Yes'?' Because shared folders aren\u2019t set up, also draft a starter company note and department note, and suggest which role should own each.':''));
 L.push('6. Shared context. Say exactly where the department\u2019s agent-instructions.txt would go in '+o.tool+(o.ctx==='Yes'?'.':', and what they should ask IT or the department owner for, since it doesn\u2019t exist yet.'));
 L.push('7. First step. Name the skill to try first and give the exact words to start it.');
 const rev=[];
 if($('opt-rate').checked)rev.push('Rate the setup experience for this scenario out of 10, with the reasons. List anything in start.txt, the interview or the skills that was unclear, conflicting or missing for this kind of client.');
 if($('opt-gaps').checked)rev.push('List gaps: repeated work in this profile that no kit skill covers, and whether a new skill or a pack change would fix it.');
 if(rev.length){L.push('');L.push('THEN REVIEW THE DRY RUN');rev.forEach(r=>L.push('- '+r));L.push('- Note anything a real run would need that this profile didn\u2019t give, such as wider access or a new connection.');}
 if($('opt-table').checked){L.push('');L.push('End with one line I can paste into a comparison sheet, separated by | : scenario | department | rating /10 | skills recommended (count) | Start this week skills | gaps | top problem in the prompt.');}
 L.push('');
 L.push('Rules: you draft only. Nothing is sent, posted or changed. Keep the reply plain and easy to skim.');
 return L.join('\n');
}
function render(){$('out').innerHTML=build(true);const t=build(false);$('count').textContent=t.length.toLocaleString()+' characters \u00b7 '+t.split(/\s+/).length.toLocaleString()+' words'}

function drawPresets(){$('presets').innerHTML=PRESETS.map((p,i)=>'<button type="button" class="dr-preset" data-i="'+i+'">'+esc(p.name)+'<small>'+esc(p.sub)+'</small></button>').join('')}
function drawSaved(){const a=load();$('saved').innerHTML=a.length?'<span class="dr-note" style="margin:6px 4px 0 0">Saved:</span>'+a.map((s,i)=>'<span class="dr-chip"><button type="button" data-load="'+i+'">'+esc(s.d.scenario||'Untitled')+'</button><button type="button" data-del="'+i+'" aria-label="Delete">\u00d7</button></span>').join(''):''}

$('presets').addEventListener('click',e=>{const b=e.target.closest('[data-i]');if(!b)return;document.querySelectorAll('#dry-run .dr-preset').forEach(x=>x.classList.toggle('on',x===b));set(PRESETS[+b.dataset.i].d);flash('Loaded '+PRESETS[+b.dataset.i].name)});
$('saved').addEventListener('click',e=>{const a=load(),l=e.target.closest('[data-load]'),d=e.target.closest('[data-del]');if(l){set(a[+l.dataset.load].d);flash('Loaded saved scenario')}if(d){a.splice(+d.dataset.del,1);store(a);drawSaved()}});
$('save').addEventListener('click',()=>{const o=get();if(!o.scenario){o.scenario='Scenario '+(load().length+1);$('scenario').value=o.scenario}const a=load().filter(s=>s.d.scenario!==o.scenario);a.push({d:o});store(a);drawSaved();render();flash('Saved in this browser')});
$('copy').addEventListener('click',async()=>{const t=build(false);try{await navigator.clipboard.writeText(t);flash('Copied. Paste it into a new chat.')}catch(e){const r=document.createRange();r.selectNodeContents($('out'));const s=getSelection();s.removeAllRanges();s.addRange(r);flash('Copy was blocked. The prompt is selected; press Ctrl+C.')}});
let ft;function flash(m){$('status').textContent=m;clearTimeout(ft);ft=setTimeout(()=>$('status').textContent='',3500)}
document.getElementById('dry-run').addEventListener('input',render);document.getElementById('dry-run').addEventListener('change',render);

drawPresets();drawSaved();
document.querySelector('#dry-run .dr-preset').classList.add('on');set(PRESETS[0].d);
}
fetch('/packs/packs.json').then(r=>r.json()).then(p=>{const e=document.getElementById('dr-kitv');if(e&&p.version)e.textContent=p.version}).catch(()=>{});

})();
