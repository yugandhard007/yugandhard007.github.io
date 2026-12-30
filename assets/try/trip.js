(()=>{
const el=id=>document.getElementById('tr-'+id), value=id=>el(id).value, set=(id,a)=>a.forEach(([v,s])=>el(id).add(new Option(s,v))), money=n=>'₹'+n.toLocaleString('en-IN')
set('from',Object.keys(tripRoutes[0].fares).sort().map(o=>[o,o[0].toUpperCase()+o.slice(1)]))
set('month','Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split(' ').map((s,i)=>[i+1,s]))
for(const k of ['days','people'])set(k,Array.from({length:k==='days'?14:12},(_,i)=>[i+1,i+1]))
const ids=['a','b','c']
for(const [j,id] of ids.entries()){
 el('cards').insertAdjacentHTML('beforeend','<div class="tr-card"><label>Destination '+(j+1)+'<select id="tr-'+id+'"></select></label><div id="tr-res'+id+'"></div></div>')
 set(id,tripRoutes.map(d=>[d.id,d.name]))
}
function draw(){
 const cap=+value('cap'),n=+value('people'),days=+value('days'),tier=+value('tier'),mo=value('month'),rooms=days===1?0:Math.ceil(n/2)
 const ok=el('cap').validity.valid&&cap>0
 const selected=ids.map(value),fits=[]
 for(const id of ids){
  const d=tripRoutes.find(r=>r.id===value(id))
  for(const opt of el(id).options)opt.disabled=opt.value!==d.id&&selected.includes(opt.value)
  const rate=d.rate[tier],fare=d.fares[value('from')][tier]
  const stay=rooms*(rate*.45*2)*(days-1)/n,daily=rate*(1-.45)*days,sub=stay+daily+fare
  const total=sub+.1*sub,base=Math.floor(total/10),pp=10*(base+Number(total-base*10>5||(total-base*10===5&&base%2===1))),cost=pp*n
  const warnings=[]
  if(!fare)warnings.push('Local trip · no return fare')
  if(d.avoid.includes(mo))warnings.push('Consider a different month')
  if(days<d.lo||days>d.hi)warnings.push('Suggested stay: '+d.lo+'–'+d.hi+' days')
  if(d.id==='andaman')warnings.push('Verify island transfers')
  if(ok&&cost<=cap&&!warnings.length)fits.push({cost,name:d.name})
  el('res'+id).innerHTML='<strong>'+money(cost)+'</strong><small>'+money(pp)+' each · '+rooms+' room'+(rooms===1?'':'s')+'</small>'+(ok?'<div class="tr-track"><i class="'+(cost>cap?'over':'')+'" style="width:'+Math.min(100,cost/cap*100)+'%"></i></div><div class="tr-balance '+(cost>cap?'tr-warn':'')+'">'+money(Math.abs(cap-cost))+(cost>cap?' over budget':' left')+'</div>':'')+'<small class="tr-season">'+(d.best.includes(mo)?'Recommended month':d.avoid.includes(mo)?'Off-season':'Outside recommended months')+'</small><div class="tr-warn">'+warnings.join(' · ')+'</div><details><summary>Trip highlight</summary>'+d.highlight+'</details>'
 }
 fits.sort((a,b)=>a.cost-b.cost)
 el('note').textContent=!ok?'Enter a group budget of ₹1 to ₹9,99,99,999 in whole rupees.':fits.length?fits[0].name+' is the lowest eligible estimate. '+money(cap-fits[0].cost)+' remaining for your group.':'Check the travel notes or adjust your budget to find a match.'
}
function reset(){for(const [k,v] of Object.entries({from:'pune',month:1,tier:0,cap:40000,people:3,days:3,a:'mumbai',b:'goa',c:'hampi'}))el(k).value=v;draw()}
document.getElementById('india-trip').addEventListener('input',draw);el('reset').onclick=reset;reset()
})()
