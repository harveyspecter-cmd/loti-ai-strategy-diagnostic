(function(){
const DOC=document.documentElement.classList.contains('doc');
const C={p:'#2a78d6',b:'#eb6834',r:'#1baf7a',v:'#7c5cff',w:'#eda100',x:'#e34948',g:'#94a3b8',n:DOC?'#1a1a2e':'#e8eefc',ink:DOC?'#1a1a2e':'#e8eefc'};
Chart.defaults.font.family='Inter,"Segoe UI",Roboto,Arial,sans-serif';
Chart.defaults.color='#9aa8c2';Chart.defaults.borderColor='#1f2b45';
Chart.defaults.plugins.legend.labels.usePointStyle=true;
Chart.defaults.plugins.legend.labels.boxWidth=8;
Chart.defaults.maintainAspectRatio=false;
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const fmt=(v,d=0)=>Number(v).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d});
const money=v=>v>=1e6?'$'+fmt(v/1e6,1)+'M':v>=1e3?'$'+fmt(v/1e3,0)+'K':'$'+fmt(v,2);
const grid={color:DOC?'#e3e8f2':'#1a2540'};
const charts={},pend={};
if(DOC){Chart.defaults.animation=false;Chart.defaults.color='#333a4d';Chart.defaults.borderColor='#d5dcea';Chart.defaults.font.family='"Times New Roman",Times,serif';Chart.defaults.font.size=13}
const lazy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const id=e.target.id;lazy.unobserve(e.target);if(pend[id]){charts[id]=new Chart(e.target,pend[id]);delete pend[id]}}}),{threshold:.25});
function mk(id,cfg){if(charts[id]){charts[id].destroy();charts[id]=new Chart(document.getElementById(id),cfg);return}
 if(DOC){charts[id]=new Chart(document.getElementById(id),cfg);return}
 if(!pend[id])lazy.observe(document.getElementById(id));pend[id]=cfg;
 cfg.options=cfg.options||{};cfg.options.animation={duration:1400,easing:'easeOutQuart',delay:c=>c.type==='data'&&c.mode==='default'?c.dataIndex*90+c.datasetIndex*150:0}}

document.addEventListener('mousemove',e=>{const c=e.target.closest&&e.target.closest('.card');if(c){const r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')}});
addEventListener('scroll',()=>{const f=document.querySelector('.hfork');if(f)f.style.transform=`translateY(${scrollY*.25}px) rotate(${scrollY*.01}deg)`;});
/* progress, nav, reveal, counters */
addEventListener('scroll',()=>{const h=document.documentElement;$('#progress').style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+'%';
  let cur='';$$('section.ch').forEach(s=>{if(s.getBoundingClientRect().top<120)cur=s.id});$$('nav.top a.ch').forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+cur))});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');
  e.target.querySelectorAll('.meter i').forEach(i=>i.style.width=i.dataset.w+'%');
  e.target.querySelectorAll('.fbar').forEach(i=>i.style.width=i.dataset.w+'%');io.unobserve(e.target)}}),{threshold:.12});
$$('.reveal').forEach(el=>io.observe(el));
$$('[data-count]').forEach(el=>{const t=+el.dataset.count,pre=el.dataset.pre||'',suf=el.dataset.suf||'';let s=null;
  const step=ts=>{if(!s)s=ts;const k=Math.min(1,(ts-s)/1400),e=1-Math.pow(1-k,3);el.textContent=pre+fmt(t*e,0)+suf;if(k<1)requestAnimationFrame(step)};requestAnimationFrame(step)});

/* hero network animation */
(function(){const cv=$('#net'),cx=cv.getContext('2d');let W,H,pts=[];
  function rs(){W=cv.width=cv.offsetWidth*devicePixelRatio;H=cv.height=cv.offsetHeight*devicePixelRatio;
    pts=Array.from({length:60},()=>({x:Math.random()*W,y:Math.random()*H,vx:(Math.random()-.5)*.4,vy:(Math.random()-.5)*.4,c:Math.random()<.5?'147,197,253':'253,186,116'}))}
  rs();addEventListener('resize',rs);
  (function f(){cx.clearRect(0,0,W,H);pts.forEach(p=>{p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>H)p.vy*=-1;
    cx.fillStyle='rgba('+p.c+',.9)';cx.beginPath();cx.arc(p.x,p.y,2.2*devicePixelRatio,0,7);cx.fill()});
    for(let i=0;i<pts.length;i++)for(let j=i+1;j<pts.length;j++){const a=pts[i],b=pts[j],d=Math.hypot(a.x-b.x,a.y-b.y);
      if(d<140*devicePixelRatio){cx.strokeStyle='rgba(148,163,184,'+(1-d/(140*devicePixelRatio))*.35+')';cx.beginPath();cx.moveTo(a.x,a.y);cx.lineTo(b.x,b.y);cx.stroke()}}
    requestAnimationFrame(f)})()})();

const I=M.internal,O=M.open_data,R=M.regression;

/* 1 tiles */
const tiles=[
 ['$23M','raised in seed and Series A, plus $1M self-funded','Variety (2025)',C.p],
 [I.headcount_last,'employees in October 2026, peak '+I.headcount_peak,'Tracxn (2026a)',C.v],
 ['290M','misuses flagged in a year, 7M deepfakes, 400K impersonators','Adaptive Security (n.d.)',C.b],
 ['99%','of costs are fixed scanning costs','Founder interview',C.r]];
$('#tiles').innerHTML=tiles.map(t=>`<div class="tile" style="--c:${t[3]}"><div class="big">${t[0]}</div><div class="lbl">${t[1]}</div><div class="src">${t[2]}</div></div>`).join('');

/* timeline */
(function(){const lanes={Funding:C.p,Partners:C.b,Products:C.r};const t0=Date.parse('2022-01-01'),t1=Date.parse('2027-01-01');
  const pos=d=>{const s=d.length===4?d+'-06-01':d.length===7?d+'-15':d;return (Date.parse(s)-t0)/(t1-t0)*100};
  let h='';Object.entries(lanes).forEach(([ln,c])=>{const ev=O.timeline.filter(e=>e.lane===ln);
    h+=`<div class="lane" style="--lc:${c}"><div class="ln" style="background:${c}22;color:${c}">${ln}</div><div class="track">`+
    ev.map((e,i)=>`<div class="ev ${i%2?'dn':'up'}" style="left:${pos(e.date)}%" title="${e.event}, ${e.date}"><div class="t">${e.event}<div class="d">${e.date}</div></div><div class="dot"></div></div>`).join('')+`</div></div>`});
  h+=`<div class="years"><div></div><div class="ys">`+[2022,2023,2024,2025,2026,2027].map(y=>`<span style="left:${(Date.parse(y+'-01-01')-t0)/(t1-t0)*100}%">${y}</span>`).join('')+`</div></div>`;
  $('#timeline').innerHTML=h})();

mk('cFund',{type:'doughnut',data:{labels:O.funding.map(f=>f.round),datasets:[{data:O.funding.map(f=>f.amount_usd/1e6),backgroundColor:[C.g,C.v,C.p],borderWidth:0}]},
  options:{cutout:'62%',plugins:{legend:{position:'right'},tooltip:{callbacks:{label:c=>c.label+' $'+c.raw+'M'}}}}});
const hc=I.headcount;
mk('cHead',{type:'line',data:{labels:hc.map(h=>h.date.slice(0,7)),datasets:[{data:hc.map(h=>h.employees),borderColor:C.p,backgroundColor:C.p+'22',fill:true,tension:.3,pointRadius:4}]},
  options:{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true,grid},x:{grid:{display:false}}}}});
$('#headCap').textContent=`Up ${I.headcount_growth_x}x from 2024, then down ${I.headcount_drop_pct}% from the June 2026 peak`;
mk('cRev',{type:'bar',data:{labels:O.revenue.map(r=>r.source),datasets:[{data:O.revenue.map(r=>r.low_usd_m===r.high_usd_m?[r.low_usd_m-0.6,r.high_usd_m+0.6]:[r.low_usd_m,r.high_usd_m]),backgroundColor:[C.v,C.b,C.p],borderRadius:6}]},
  options:{indexAxis:'y',plugins:{legend:{display:false},tooltip:{callbacks:{label:c=>{const r=O.revenue[c.dataIndex];return r.low_usd_m===r.high_usd_m?'$'+r.low_usd_m+'M':'$'+r.low_usd_m+' to '+r.high_usd_m+'M'}}}},scales:{x:{title:{display:true,text:'$M'},grid}}}});

/* 2 gauges */
function gauge(el,val,max,txt,c){const a=Math.PI*(val/max);const x=75-60*Math.cos(a),y=80-60*Math.sin(a);
  $(el).innerHTML=`<svg viewBox="0 0 150 96"><path d="M15 80 A60 60 0 0 1 135 80" fill="none" stroke="${DOC?'#e3e8f2':'#1f2b45'}" stroke-width="14" stroke-linecap="round"/><path d="M15 80 A60 60 0 0 1 ${x.toFixed(1)} ${y.toFixed(1)}" fill="none" stroke="${c}" stroke-width="14" stroke-linecap="round" class="arc" pathLength="200" style="--off:0"/></svg><div class="gv" style="color:${c}">${txt}</div>`}
gauge('#g1',7,10,'7/10',C.b);gauge('#g2',70,100,'70%',C.p);gauge('#g3',99,100,'99%',C.r);gauge('#g4',3,5,'2 to 3',C.v);

/* 3 hypothesis cards */
const H=[
 {id:'H1',c:C.p,t:'Partners lift licensing volume',x:'Live GenAI integrations',y:'Daily verification calls, paid clearances',z:'Platforms need cleared likenesses at prompt speed',v:'Partly supported',vc:'#d9f1e6',vt:'#0f6b49'},
 {id:'H2',c:C.v,t:'Tier predicts opt-in',x:'Celebrity tier and country',y:'Licensing opt-in, prices set',z:'Mid-tier and Indian talent seek income',v:'Plausible, untested',vc:'#fdf4dd',vt:'#a26f00'},
 {id:'H3',c:'#0ea5b7',t:'Tenure lifts opt-in',x:'Months on Watchtower',y:'Licensing opt-in',z:'Protection builds the trust to license',v:'Plausible, untested',vc:'#fdf4dd',vt:'#a26f00'},
 {id:'H4',c:C.b,t:'Own tool earns paid generations',x:'Pilot access for small advertisers',y:'Paid generations, repeat rate',z:'Legal celebrity content is otherwise costly',v:'Weak, risky',vc:'#fdecec',vt:'#a12b2a'},
 {id:'H5',c:C.r,t:'Parallel bets keep quality',x:'Engineer-weeks on POCs',y:'Takedown success and time',z:'Costs are 99% fixed, AI lifts engineering output',v:'Mixed',vc:'#eef2f6',vt:'#475569'}];
$('#hcards').innerHTML=H.map((h,i)=>`<div class="hc" style="--k:${i}"><div class="hid"><b style="background:${h.c}">${h.id}</b></div><h4>${h.t}</h4><div class="xyz"><span><em>X</em>${h.x}</span><span><em>Y</em>${h.y}</span><span><em>Z</em>${h.z}</span></div><div class="verd" style="background:${h.vc};color:${h.vt}">${h.v}</div></div>`).join('');
$('#tMod').innerHTML='<tr><th>Moderator</th><th>Predicted effect</th><th>Measure</th></tr>'+I.moderators.map(m=>`<tr><td>${m[0]}</td><td>${m[1]}</td><td>${m[2]}</td></tr>`).join('');

/* 4 C1 */
const vcol={'Partly supported':C.r,'Plausible untested':C.w,'Weak risky':C.x,'Mixed':C.g};
$('#tEvid').innerHTML='<tr><th>H</th><th>For</th><th>Against or missing</th><th>Verdict</th></tr>'+I.evidence.map(e=>`<tr><td><b>${e.id}</b><br><small>${e.hypothesis}</small></td><td>${e.evidence_for}</td><td>${e.evidence_against}</td><td><span class="chip" style="background:${vcol[e.verdict]}22;color:${vcol[e.verdict]}">${e.verdict}</span></td></tr>`).join('');
mk('cEvid',{type:'bubble',data:{datasets:I.evidence.map(e=>({label:e.id+' '+e.hypothesis,data:[{x:e.evidence_strength_0_4,y:e.decision_weight_0_4,r:16}],backgroundColor:vcol[e.verdict]+'cc',borderColor:'#fff',borderWidth:2}))},
  options:{plugins:{legend:{position:'bottom'},tooltip:{callbacks:{label:c=>c.dataset.label+', '+I.evidence[c.datasetIndex].verdict}}},
  scales:{x:{min:0,max:4,title:{display:true,text:'strength of evidence today'},grid},y:{min:0,max:4.5,title:{display:true,text:'weight in the decision'},grid}}},
  plugins:[{id:'quad',beforeDraw(ch){const{ctx,chartArea:a,scales:{x,y}}=ch;ctx.save();ctx.fillStyle='rgba(27,175,122,.08)';ctx.fillRect(x.getPixelForValue(2),a.top,a.right-x.getPixelForValue(2),y.getPixelForValue(2)-a.top);
    ctx.fillStyle='#11875d';ctx.font='600 12px Inter,Arial';ctx.fillText('Act on it',a.right-70,a.top+16);ctx.fillStyle='#a12b2a';ctx.fillText('Test first',a.left+8,a.top+16);ctx.restore()}}]});

/* C2 */
const ts=I.tce_score;
mk('cTce',{type:'bar',data:{labels:['Asset specificity','Frequency','Uncertainty'],datasets:[{label:'Rights and consent layer',data:[ts.rights_layer.specificity,ts.rights_layer.frequency,ts.rights_layer.uncertainty],backgroundColor:C.r,borderRadius:6},{label:'Generation models',data:[ts.generation.specificity,ts.generation.frequency,ts.generation.uncertainty],backgroundColor:C.p,borderRadius:6}]},
  options:{scales:{y:{min:0,max:3,ticks:{stepSize:1,callback:v=>['','Low','Medium','High'][v]},grid}},plugins:{legend:{position:'bottom'}}}});
$('#tTce').innerHTML='<tr><th>Factor</th><th>Rights layer</th><th>Generation</th></tr>'+I.tce.map(t=>`<tr><td><b>${t.factor}</b></td><td>${t.rights_layer}</td><td>${t.generation}</td></tr>`).join('');

/* C3 breakeven */
function be(){const p=+$('#sPrice').value,f=+$('#sFixed').value*1e6,v=+$('#sVar').value/100;const cm=p*(1-v),need=f/cm;
  $('#oPrice').textContent=money(p);$('#oFixed').textContent='$'+$('#sFixed').value+'M';$('#oVar').textContent=$('#sVar').value+'%';
  $('#oNeed').textContent=fmt(need,0);$('#oRev').textContent=money(need*p);$('#oCm').textContent=money(cm);
  const prices=[];for(let x=12000;x<=96000;x+=6000)prices.push(x);
  const ds=[8,10,12].map((F,i)=>({label:'$'+F+'M fixed',data:prices.map(x=>F*1e6/(x*(1-v))),borderColor:C.p,backgroundColor:C.p,borderWidth:2,pointRadius:0,tension:.3,borderDash:i===1?[]:[5,4],borderColor:[C.p+'77',C.p,C.p+'bb'][i]}));
  ds.push({label:'Your scenario',data:prices.map(x=>x===Math.round(p/6000)*6000?need:null),pointRadius:7,backgroundColor:C.b,borderColor:'#fff',showLine:false});
  if(charts.cBE){charts.cBE.data.datasets=ds;charts.cBE.update('none')}else mk('cBE',{type:'line',data:{labels:prices.map(x=>'$'+x/1000+'K'),datasets:ds},options:{plugins:{legend:{position:'bottom'}},scales:{y:{min:0,max:1200,title:{display:true,text:'clients'},grid},x:{grid:{display:false}}}}})}
['#sPrice','#sFixed','#sVar'].forEach(s=>$(s).addEventListener('input',be));be();

/* licensing sizing */
function lic(){const a=+$('#sAtt').value,f=+$('#sFee').value;const uses=600e6*a/100,rev=uses*f;
  $('#oAtt').textContent=a.toFixed(2)+'%';$('#oFee').textContent='$'+f.toFixed(2);$('#oUses').textContent=fmt(uses/1e6,1)+'M';$('#oLic').textContent=money(rev);$('#oLicBE').textContent=fmt(rev/1e7*100,0)+'%'}
['#sAtt','#sFee'].forEach(s=>$(s).addEventListener('input',lic));lic();

/* C4 */
mk('cHead2',{type:'line',data:{labels:hc.map(h=>h.date.slice(0,7)),datasets:[{label:'Employees',data:hc.map(h=>h.employees),borderColor:C.v,backgroundColor:C.v+'22',fill:true,tension:.25,pointRadius:5,pointBackgroundColor:hc.map(h=>h.employees===I.headcount_peak?C.b:C.v)}]},
  options:{plugins:{legend:{display:false},tooltip:{callbacks:{afterLabel:c=>'Source '+hc[c.dataIndex].source}}},scales:{y:{beginAtZero:true,grid}}}});
$('#h5note').innerHTML=`Headcount fell ${I.headcount_drop_pct}% from ${I.headcount_peak} to ${I.headcount_last} just as Interchange (April 2026) and the consumer app (November 2026) launched. Engineer time is tight, so runway moderates H5.`;

/* C5 */
function inter(){const b3=+$('#sB3').value;$('#oB3').textContent=b3;const f=(x,m)=>20+40*x+10*m+b3*x*m;
  const ds=[{label:'No approval rule (M = 0)',data:[f(0,0),f(1,0)],borderColor:C.g,backgroundColor:C.g,borderWidth:3},{label:'Approval rule in force (M = 1)',data:[f(0,1),f(1,1)],borderColor:C.p,backgroundColor:C.p,borderWidth:3}];
  if(charts.cInter){charts.cInter.data.datasets=ds;charts.cInter.update()}else mk('cInter',{type:'line',data:{labels:['No integration (X = 0)','Integration (X = 1)'],datasets:ds},options:{plugins:{legend:{position:'bottom'}},scales:{y:{min:0,max:200,title:{display:true,text:'licensing volume index'},grid}}}});
  $('#interNote').textContent=b3>0?'A steeper rule line means approval rules amplify the partner effect, favouring regulated markets such as India.':b3<0?'A flatter rule line means rules substitute for partners, so integrations matter less where law already forces approval.':'Parallel lines mean the rule shifts volume but does not change the partner effect.'}
$('#sB3').addEventListener('input',inter);inter();
$('#tSpec').innerHTML='<tr><th>H</th><th>Unit</th><th>Y</th><th>X</th><th>M</th><th>Controls</th><th>Supports if</th></tr>'+I.specs.map(s=>`<tr><td><b>${s.h}</b></td><td>${s.unit}</td><td>${s.y}</td><td>${s.x}</td><td>${s.m}</td><td>${s.controls}</td><td>${s.supports_if.replace(/b(\d)/g,'&beta;<sub>$1</sub>')}</td></tr>`).join('');

/* 5 funnel */
const S=R.samples;const fn=[[S.raw,'All Tracxn peers','#334155'],[S.C_survival,'C, survival, founding year known',C.g],[S.B_funding,'B, funding, amount known or unfunded',C.p],[S.A_employees,'A, firm size, employees known',C.v]];
$('#funnel').innerHTML=fn.map(f=>`<div class="fbar" data-w="${f[0]/S.raw*100}" style="background:${f[2]}"><span>${f[1]}</span><small>${f[0]}</small></div>`).join('');
$('#fdisc').textContent=S.funding_disclosed;

/* scatter */
function lin(pts){const n=pts.length,mx=pts.reduce((s,p)=>s+p[0],0)/n,my=pts.reduce((s,p)=>s+p[1],0)/n;let sxy=0,sxx=0;pts.forEach(p=>{sxy+=(p[0]-mx)*(p[1]-my);sxx+=(p[0]-mx)**2});const b=sxy/sxx;return[my-b*mx,b]}
function rnd(i){const x=Math.sin(i*99.13)*43758.5;return x-Math.floor(x)-.5}
function scatter(k){const src=k==='f'?R.scatter_funding:R.scatter_employees;const ds=[];
  [[0,'Founded before 2022',C.g],[1,'Founded 2022 or later',C.p]].forEach(([g,l,c])=>{const pts=src.filter(p=>p[2]===g);const[a,b]=lin(pts);
    ds.push({type:'scatter',label:l,data:pts.map((p,i)=>({x:p[0]+rnd(i+g*500)*.35,y:p[1]})),backgroundColor:c+'99',pointRadius:4});
    ds.push({type:'line',label:l+' fit',data:[{x:1,y:a+b},{x:8,y:a+8*b}],borderColor:c,borderWidth:3,pointRadius:0})});
  mk('cScatter',{type:'scatter',data:{datasets:ds},options:{plugins:{legend:{position:'bottom',labels:{filter:i=>!i.text.endsWith('fit')}}},scales:{x:{min:0.5,max:8.5,title:{display:true,text:'scope, business segments'},grid},y:{title:{display:true,text:k==='f'?'log(1 + funding $)':'log employees'},grid}}}})}
$$('[data-sc]').forEach(b=>b.addEventListener('click',()=>{$$('[data-sc]').forEach(x=>x.classList.remove('on'));b.classList.add('on');scatter(b.dataset.sc)}));scatter('f');

/* forest + coefficient table */
const models=[...new Set(R.coefficients.map(c=>c.model))];
$('#selModel').innerHTML=models.map(m=>`<option ${m==='B2_log_funding_interaction'?'selected':''}>${m}</option>`).join('');
function forest(m){const d=R.coefficients.filter(c=>c.model===m&&c.term!=='Intercept');const f=R.fit[m];
  mk('cForest',{type:'bar',data:{labels:d.map(c=>c.term),datasets:[{label:'95% CI',data:d.map(c=>[c.ci_low,c.ci_high]),backgroundColor:d.map(c=>c.p<.05?C.b+'66':C.g+'55'),borderRadius:4,barThickness:10},
    {type:'scatter',label:'Estimate',data:d.map(c=>({x:c.coef,y:c.term})),backgroundColor:d.map(c=>c.p<.05?C.b:'#64748b'),pointRadius:6}]},
    options:{indexAxis:'y',plugins:{legend:{display:false},tooltip:{callbacks:{label:c=>{const r=d[c.dataIndex];return `${r.term} ${r.coef} [${r.ci_low}, ${r.ci_high}] p = ${r.p}`}}}},scales:{x:{grid},y:{grid:{display:false}}}},
    plugins:[{id:'zero',afterDraw(ch){const{ctx,chartArea:a,scales:{x}}=ch;const z=x.getPixelForValue(0);ctx.save();ctx.strokeStyle=C.n;ctx.beginPath();ctx.moveTo(z,a.top);ctx.lineTo(z,a.bottom);ctx.stroke();ctx.restore()}}]});
  const all=R.coefficients.filter(c=>c.model===m);
  $('#fitLine').innerHTML=`<span class="mono">${f.formula}</span> &middot; ${f.type==='ols'?'OLS, HC1':'Logit'} &middot; n = ${f.n} &middot; `+(f.type==='ols'?`R&sup2; ${f.r2}, adj. R&sup2; ${f.adj_r2}, F-test p ${f.f_p}`:`pseudo R&sup2; ${f.pseudo_r2}, LR test p ${f.llr_p}`);
  $('#tCoef').innerHTML='<tr><th>Term</th><th>Coef.</th><th>SE</th><th>z</th><th>p</th><th>95% CI</th><th></th></tr>'+all.map(c=>`<tr><td class="mono">${c.term}</td><td class="n">${c.coef.toFixed(3)}</td><td class="n">${c.se.toFixed(3)}</td><td class="n">${c.z.toFixed(2)}</td><td class="n">${c.p.toFixed(3)}</td><td class="n">${c.ci_low.toFixed(2)} to ${c.ci_high.toFixed(2)}</td><td>${c.p<.01?'<span class="sig y">***</span>':c.p<.05?'<span class="sig y">**</span>':c.p<.1?'<span class="sig m">*</span>':'<span class="sig n">ns</span>'}</td></tr>`).join('')}
$('#selModel').addEventListener('change',e=>forest(e.target.value));forest('B2_log_funding_interaction');

/* slopes */
const sl=R.simple_slopes;
mk('cSlopes',{type:'bar',data:{labels:sl.map(s=>s.model==='log_funding'?'Log funding':'Log employees'),datasets:[{label:'Older firms',data:sl.map(s=>s.older_slope),backgroundColor:C.g,borderRadius:6},{label:'GenAI-era firms',data:sl.map(s=>s.genai_slope),backgroundColor:C.p,borderRadius:6}]},
  options:{plugins:{legend:{position:'bottom'},tooltip:{callbacks:{afterLabel:c=>{const s=sl[c.dataIndex];return c.datasetIndex?`95% CI ${s.genai_ci_low} to ${s.genai_ci_high}`:`p = ${s.older_p}`}}}},scales:{y:{min:-0.6,grid,title:{display:true,text:'effect of one more segment'}}}},
  plugins:[{id:'ci',afterDatasetsDraw(ch){const{ctx,scales:{y}}=ch;const meta=ch.getDatasetMeta(1);ctx.save();ctx.strokeStyle=C.n;ctx.lineWidth=2;
    meta.data.forEach((bar,i)=>{const s=sl[i];const t=y.getPixelForValue(s.genai_ci_high),b=y.getPixelForValue(s.genai_ci_low);ctx.beginPath();ctx.moveTo(bar.x,t);ctx.lineTo(bar.x,b);ctx.moveTo(bar.x-6,t);ctx.lineTo(bar.x+6,t);ctx.moveTo(bar.x-6,b);ctx.lineTo(bar.x+6,b);ctx.stroke()});ctx.restore()}}]});

/* funded share */
const bk=['1 segment','2 to 3 segments','4 or more segments'];const fs=R.funded_share;
const gs=(era)=>bk.map(b=>{const r=fs.find(x=>x.era===era&&x.bucket===b);return r?Math.round(r.funded_share*100):0});
mk('cShare',{type:'bar',data:{labels:bk,datasets:[{label:'Founded before 2022',data:gs('Founded before 2022'),backgroundColor:C.g,borderRadius:6},{label:'Founded 2022 or later',data:gs('Founded 2022 or later'),backgroundColor:C.p,borderRadius:6}]},
  options:{plugins:{legend:{position:'bottom'},tooltip:{callbacks:{label:c=>{const era=c.dataset.label;const r=fs.find(x=>x.era===era&&x.bucket===bk[c.dataIndex]);return `${era} ${c.raw}% of ${r.n} firms`}}}},scales:{y:{min:0,max:70,ticks:{callback:v=>v+'%'},grid}}},
  plugins:[{id:'lbl',afterDatasetsDraw(ch){const{ctx}=ch;ctx.save();ctx.font='600 12px Inter,Arial';ctx.fillStyle=C.ink;ctx.textAlign='center';ch.data.datasets.forEach((d,i)=>ch.getDatasetMeta(i).data.forEach((b,j)=>ctx.fillText(d.data[j]+'%',b.x,b.y-6)));ctx.restore()}}]});

/* fit table */
const key={A1_log_employees_main:'Log employees, main',A2_log_employees_interaction:'Log employees, X × M',A3_log_employees_robust:'Log employees, + deepfake',B1_log_funding_main:'Log funding, main',B2_log_funding_interaction:'Log funding, X × M',B3_log_funding_robust:'Log funding, + deepfake',B4_funded_logit:'Funded, logit X × M',C1_survival_logit:'Survival, logit'};
const g=(m,t)=>R.coefficients.find(c=>c.model===m&&c.term===t);
const cell=c=>c?`${c.coef>0?'+':''}${c.coef.toFixed(2)} <small>(p ${c.p.toFixed(3)})</small>`:'&middot;';
$('#tFit').innerHTML='<tr><th>Model</th><th>n</th><th>scope</th><th>scope &times; genai</th><th>Fit</th></tr>'+models.map(m=>{const f=R.fit[m];return `<tr><td>${key[m]}</td><td class="n">${f.n}</td><td class="n">${cell(g(m,'scope'))}</td><td class="n">${cell(g(m,'scope:genai'))}</td><td class="n">${f.type==='ols'?'R² '+f.r2:'ps. R² '+f.pseudo_r2}</td></tr>`}).join('');

mk('cHist',{type:'bar',data:{labels:R.scope_distribution.map(s=>s.scope),datasets:[{data:R.scope_distribution.map(s=>s.firms),backgroundColor:C.v,borderRadius:5}]},options:{plugins:{legend:{display:false}},scales:{x:{title:{display:true,text:'segments'},grid:{display:false}},y:{grid}}}});
const cty=R.countries.slice(0,7);
mk('cCountry',{type:'bar',data:{labels:cty.map(c=>c.country),datasets:[{data:cty.map(c=>c.firms),backgroundColor:cty.map((c,i)=>[C.p,C.g,C.b,C.v,C.r,C.w,'#0ea5b7'][i]),borderRadius:5}]},options:{indexAxis:'y',plugins:{legend:{display:false}},scales:{x:{grid}}}});
mk('cStage',{type:'doughnut',data:{labels:R.stages.map(s=>({UF:'Unfunded',FR:'Funded, round undisclosed',ACQ:'Acquired'}[s.stage]||s.stage)),datasets:[{data:R.stages.map(s=>s.firms),backgroundColor:[C.g,C.p,C.v,C.x,C.b,C.r,C.w,'#0ea5b7','#334155'],borderWidth:0}]},options:{cutout:'55%',plugins:{legend:{position:'right',labels:{font:{size:10}}}}}});

$('#tDesc').innerHTML='<tr><th>Sample</th><th>Variable</th><th>n</th><th>Mean</th><th>SD</th><th>Min</th><th>Median</th><th>Max</th></tr>'+DESC.map(d=>`<tr><td>${d.sample}</td><td class="mono">${d.variable}</td><td class="n">${fmt(d.count)}</td><td class="n">${fmt(d.mean,2)}</td><td class="n">${fmt(d.std,2)}</td><td class="n">${fmt(d.min,2)}</td><td class="n">${fmt(d['50%'],2)}</td><td class="n">${fmt(d.max,0)}</td></tr>`).join('');

/* 6 */
const stc={Confirmed:C.r,Consistent:C.r,'Three co-founders':C.r,'Close to the interview\'s 41':C.p,Unknown:C.x,'Company claim':C.w,'Partly verified':C.w,Benchmark:C.v};
$('#tClaims').innerHTML='<tr><th>Claim or metric</th><th>Public evidence</th><th>Status</th></tr>'+O.claims.map(c=>`<tr><td><b>${c.claim}</b></td><td>${c.public_evidence}</td><td><span class="chip" style="background:${(stc[c.status]||C.g)}22;color:${stc[c.status]||C.g}">${c.status}</span></td></tr>`).join('');
const pl=O.platforms;
mk('cPlat',{type:'bar',data:{labels:pl.map(p=>p.platform),datasets:[{data:pl.map(p=>p.takedown_success_pct),backgroundColor:pl.map((p,i)=>i===0?C.b:i===3?C.r:C.g),borderRadius:6}]},
  options:{indexAxis:'y',plugins:{legend:{display:false}},scales:{x:{min:0,max:100,ticks:{callback:v=>v+'%'},grid}}},
  plugins:[{id:'v',afterDatasetsDraw(ch){const{ctx}=ch;ctx.save();ctx.font='700 12px Inter,Arial';ch.getDatasetMeta(0).data.forEach((b,i)=>{ctx.fillStyle='#fff';ctx.textAlign='right';ctx.fillText(pl[i].takedown_success_pct+'%',b.x-8,b.y+4)});ctx.restore()}}]});
const kl=O.kling;
mk('cKling',{type:'bar',data:{labels:kl.map(k=>k.date.slice(0,7)),datasets:[{data:kl.map(k=>k.arr_usd_m),backgroundColor:[C.g,C.v,C.p],borderRadius:8}]},
  options:{plugins:{legend:{display:false}},scales:{y:{beginAtZero:true,title:{display:true,text:'annual run rate, $M'},grid}}},
  plugins:[{id:'v',afterDatasetsDraw(ch){const{ctx}=ch;ctx.save();ctx.font='700 13px Inter,Arial';ctx.fillStyle=C.ink;ctx.textAlign='center';ch.getDatasetMeta(0).data.forEach((b,i)=>ctx.fillText('$'+kl[i].arr_usd_m+'M',b.x,b.y-8));ctx.restore()}}]});
$('#klingNote').textContent=`Kling's run rate grew ${O.kling_multiple}x in a year, so a mid-sized partner can carry real licensing volume. Supports H1.`;

/* 8 pillars */
const pil=[['H1 partners lift volume, partly supported',72,C.r],['Make-or-buy, make rights, buy generation',80,C.r],['External test, no premium for young broad firms',60,C.p],['H2 and H3 supply of faces, plausible',40,C.w],['H4 own tool demand, weak',18,C.x],['H5 capacity for parallel bets, mixed',45,C.g]];
$('#pillars').innerHTML=pil.map(p=>`<div class="small" style="color:var(--ink2);font-size:13.5px">${p[0]}</div><div class="meter" style="background:#1a2540"><i data-w="${p[1]}" style="background:${p[2]}"></i></div>`).join('');
$('#pillars').closest('.reveal').classList.contains('in')&&$$('#pillars .meter i').forEach(i=>i.style.width=i.dataset.w+'%');

/* gate checker */
function gate(){const pa=+$('#sPart').value,ca=+$('#sCalls').value,ge=+$('#sGen').value,ru=+$('#sRun').value,tk=+$('#sTk').value;
  $('#oPart').textContent=pa;$('#oCalls').textContent=(ca>0?'+':'')+ca+'%';$('#oGen').textContent=fmt(ge);$('#oRun').textContent=ru;$('#oTk').textContent=tk+'%';
  const L=[['H1 partner calls rising after 3 months',pa>=1&&ca>0],['H4 paid generations pass 5,000 a month',ge>=5000],['H5 runway at least 18 months',ru>=18],['H5 takedown success at least 90%',tk>=90]];
  $('#lamps').innerHTML=L.map(l=>`<div class="lamp"><i style="background:${l[1]?C.r:C.x}"></i>${l[0]}</div>`).join('');
  let d,c;
  if(!(ru>=18&&tk>=90)){d='Narrow to the stronger path and protect Watchtower quality';c=C.x}
  else if(pa>=1&&ca>0&&ge>=5000){d='Both paths pass. Scale partners and grow the own tool';c=C.v}
  else if(pa>=1&&ca>0){d='Partner. Keep the own tool as a gated pilot';c=C.r}
  else if(ge>=5000){d='Partner calls flat but customers pay. Run a build POC to scale';c=C.b}
  else{d='Neither signal yet. Run a build POC and push integrations';c=C.w}
  $('#decision').textContent=d;$('#decision').style.background=c+'1f';$('#decision').style.color=c}
['#sPart','#sCalls','#sGen','#sRun','#sTk'].forEach(s=>$(s).addEventListener('input',gate));gate();


/* sankey */
var ri;
(function(){const fs=R.funded_share,eras=['Founded before 2022','Founded 2022 or later'],bk=['1 segment','2 to 3 segments','4 or more segments'];
 const ec={'Founded before 2022':'#94a3b8','Founded 2022 or later':'#2a78d6'};const S=document.getElementById('sankey');const tot=fs.reduce((s,r)=>s+r.n,0);const H=360,k=H/tot,gap=10;
 let out='';const nE={},nB={};let y=20;
 eras.forEach(e=>{const n=fs.filter(r=>r.era===e).reduce((s,r)=>s+r.n,0);nE[e]={y,h:n*k,n,o:0};y+=n*k+gap*2});
 y=10;eras.forEach(e=>bk.forEach(b=>{const r=fs.find(x=>x.era===e&&x.bucket===b);nB[e+b]={y,h:r.n*k,r,o:0};y+=r.n*k+gap}));
 const fN=fs.reduce((s,r)=>s+Math.round(r.n*r.funded_share),0);const nF={Funded:{y:40,h:fN*k,o:0},'Not funded':{y:40+fN*k+40,h:(tot-fN)*k,o:0}};
 const rib=(x0,y0,h0,x1,y1,c,op,ttl)=>{const m=(x0+x1)/2;ri=(typeof ri==='number'?ri+1:0);return `<path style="--d:${ri}" d="M${x0} ${y0} C${m} ${y0} ${m} ${y1} ${x1} ${y1} L${x1} ${y1+h0} C${m} ${y1+h0} ${m} ${y0+h0} ${x0} ${y0+h0}Z" fill="${c}" opacity="${op}"><title>${ttl}</title></path>`};
 eras.forEach(e=>bk.forEach(b=>{const N=nB[e+b],E=nE[e];out+=rib(170,E.y+E.o,N.h,420,N.y,ec[e],.55,`${e}, ${b}: ${N.r.n} firms`);E.o+=N.h;
   const f=Math.round(N.r.n*N.r.funded_share),u=N.r.n-f;[[f,'Funded','#1baf7a'],[u,'Not funded','#475569']].forEach(([c,lab,col])=>{if(!c)return;const T=nF[lab];out+=rib(560,N.y+N.o,c*k,820,T.y+T.o,col,.5,`${e}, ${b}: ${c} ${lab.toLowerCase()}`);N.o+=c*k;T.o+=c*k})}));
 eras.forEach(e=>{const E=nE[e];out+=`<rect x="150" y="${E.y}" width="20" height="${E.h}" rx="4" fill="${ec[e]}"/><text x="140" y="${E.y+E.h/2}" text-anchor="end" font-weight="700">${e.replace('Founded ','')}</text><text x="140" y="${E.y+E.h/2+16}" text-anchor="end" fill="#8391ab">${E.n} firms</text>`});
 Object.values(nB).forEach(N=>{out+=`<rect x="420" y="${N.y}" width="140" height="${Math.max(N.h,2)}" rx="4" fill="${DOC?'#e6edf8':'#1a2540'}"/><text x="490" y="${N.y+N.h/2+4}" text-anchor="middle" font-size="11">${N.r.bucket}, ${Math.round(N.r.funded_share*100)}%</text>`});
 Object.entries(nF).forEach(([l,T])=>{out+=`<rect x="820" y="${T.y}" width="20" height="${T.h}" rx="4" fill="${l==='Funded'?'#1baf7a':'#475569'}"/><text x="850" y="${T.y+T.h/2}" font-weight="700">${l}</text><text x="850" y="${T.y+T.h/2+16}" fill="#8391ab">${l==='Funded'?fN:tot-fN} firms</text>`});
 S.innerHTML=out})();
/* seesaw */
(function(){const W=[['p',3,'H1 Kling and Seedance integrating after one POC',1],['p',2,'Make-or-buy logic says buy generation',1],['p',2,'Peers show no funding premium for young broad firms',1],['p',1,'Mid-sized partners growing fast, Kling 5x',1],['b',2,'Only Loti can generate celebrity content with consent',1],['b',2,'Largest platforms resist an outside approver',1],['b',1,'Partners may build their own licensing',1],['b',0.5,'H4 own-tool demand, no paid generations yet',1]];
 const box=document.getElementById('weights');box.innerHTML=W.map((w,i)=>`<label><input type="checkbox" data-i="${i}" checked><span style="color:${w[0]==='p'?'#93c5fd':'#fdba74'};font-weight:800">${w[0]==='p'?'P':'B'}</span>${w[2]}<span class="wt">+${w[1]}</span></label>`).join('');
 function up(){let p=0,b=0;box.querySelectorAll('input').forEach(c=>{const w=W[c.dataset.i];if(c.checked){w[0]==='p'?p+=w[1]:b+=w[1]}});
  const ang=Math.max(-14,Math.min(14,(b-p)*4));document.getElementById('plank').style.transform=`rotate(${ang}deg)`;
  document.getElementById('sP').textContent=p;document.getElementById('sB').textContent=b;
  document.getElementById('tilt').textContent=p>b?'Evidence tips toward partnering':p<b?'Evidence tips toward building':'Evidence is balanced'}
 box.addEventListener('change',up);setTimeout(up,600)})();

/* refs */
$('#refs').innerHTML=REFS.map(r=>`<p>${r.pre}${r.url?`<a href="${r.url}" target="_blank" rel="noopener"><i>${r.title}</i></a>`:`<i>${r.title}</i>`}${r.post}</p>`).join('');
})();
