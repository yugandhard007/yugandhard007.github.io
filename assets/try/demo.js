(() => {
const data=[[17995019, 1692873, 8117, 1680], [23366733, 6744948, 12997, 2566], [16905876, 9203231, 10359, 3748], [16782558, 3984665, 11148, 2874], [22554020, 6207332, 12772, 4570], [15636568, 5101802, 10191, 3423]];
const baseURL=document.currentScript.src
const $ = id=>document.getElementById(id)
const file=name=>new URL(name,baseURL).href
const gbp=n=>new Intl.NumberFormat('en-GB',{style:'currency',currency:'GBP'}).format(n/100)
const number=n=>n.toLocaleString('en-GB')
const periods=data.map((_,i)=>String(5*i+1).padStart(2,'0')+'–'+String(5*i+5).padStart(2,'0'))
const peak=Math.max(...data.map(([a,b])=>a+b))
let filtered=false
const buttons=data.map(([a,b],i)=>{
  $('period').add(new Option(periods[i]+' Nov',i))
  const btn=document.createElement('button')
  btn.setAttribute('aria-label',periods[i]+' November, '+gbp(b)+' without ID')
  btn.innerHTML='<b style="height:'+a/peak*84+'px"><i style="height:'+b/peak*84+'px"></i></b>'+periods[i]
  btn.onclick=()=>{$('period').value=$('period').value===String(i)?'all':i;updateSales()}
  $('salesBars').append(btn)
  return btn
})
function updateSales(){
  const range=$('period').value
  const [a,b,n,m]=range==='all'?data.reduce((row,next)=>row.map((x,i)=>x+next[i])):data[range]
  buttons.forEach((btn,i)=>btn.setAttribute('aria-pressed',String(i)===range))
  $('salesOutput').innerHTML='<strong>'+gbp(filtered?a:a+b)+'</strong><span>'+number(filtered?n:n+m)+' invoice lines · '+(filtered?'With ID only':'All eligible sales')+'</span>'
  $('idOnly').setAttribute('aria-checked',filtered)
  $('explain').innerHTML='<b>'+gbp(b)+' · '+(100*b/(a+b)).toFixed(2)+'%</b> of net sales '+(filtered?'excluded':'without an ID')+' across '+number(m)+' lines. '+(range==='all'?'Pick a bar to investigate.':'Select Nov 2011 to reset.')
}
$('period').onchange=updateSales
$('idOnly').onclick=()=>{filtered=!filtered;updateSales()}
updateSales()
const names=['Sienna suede','Ivory cable','Midnight wool','Olive bomber','Merlot cardigan']
let active=0,pinned=null
const bag=[],modal=$('labModal'),inside=$('insideLab')
const rail=names.map((name,i)=>{
  const b=document.createElement('button')
  b.title=name
  b.innerHTML='<img loading="lazy" src="'+file(i+'.png')+'" alt="'+name+'">'
  b.onclick=()=>{if(i===pinned)pinned=active;active=i;renderLook()}
  $('rail').append(b)
  return b
})
function renderLook(){
  const model=$('model').value
  const ids=pinned===null?[active]:[pinned,active]
  document.querySelector('#loom .looks').replaceChildren(...ids.map(i=>{
    const image=new Image()
    image.loading='lazy'
    image.alt=names[i]+' on '+$('model').selectedOptions[0].text
    image.src=file($('renderType').value+model+'-'+i+'.webp')
    return image
  }))
  rail.forEach((b,i)=>b.setAttribute('aria-pressed',i===active))
  $('piece').textContent=names[active]
  $('pinLook').textContent=pinned===null?'Compare':'Single'
  $('notice').textContent=pinned===null?'':'Left · '+names[pinned]+'   /   Right · '+names[active]
  const size=$('size').value
  $('size').replaceChildren(...['S','M','L'].map(s=>{
    const o=new Option(s,s)
    if(active===1&&s==='M'){o.disabled=true;o.text='M sold out'}
    return o
  }))
  $('size').value=active===1&&size==='M'?'S':size||'S'
}
$('pinLook').onclick=()=>{
  if(pinned===null){pinned=active;active=(active+1)%names.length}
  else pinned=null
  renderLook()
}
$('model').onchange=renderLook
$('renderType').onchange=renderLook
function showBag(){
  inside.innerHTML='<h3>Demo bag</h3><p>'+(bag.length?'Sample items only. No payment or order.':'Your demo bag is empty.')+'</p>'
  bag.forEach((line,i)=>{
    const row=document.createElement('div'),btn=document.createElement('button')
    btn.textContent='Remove'
    btn.onclick=()=>{bag.splice(i,1);countBag();$('notice').textContent='Removed '+line;showBag()}
    row.append(line,btn);inside.append(row)
  })
  if(!modal.open)modal.showModal()
}
function countBag(){$('bag').textContent='Bag ('+bag.length+')'}
$('addLook').onclick=()=>{
  if(!$('size').value||$('size').selectedOptions[0].disabled)return
  const line=names[active]+' · '+$('size').value
  bag.push(line);countBag();$('notice').textContent='Added '+line+' to the demo bag.'
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches)$('bag').animate([{transform:'scale(1)'},{transform:'scale(1.16)'},{transform:'scale(1)'}],350)
}
$('bag').onclick=showBag
$('closeLab').onclick=()=>modal.close()
modal.onclose=()=>inside.replaceChildren()
document.querySelectorAll('#product [data-film]').forEach(b=>b.onclick=()=>{
  const v=document.createElement('video')
  v.controls=true;v.playsInline=true;v.src=file(b.dataset.film+'.mp4')
  v.setAttribute('aria-label',b.closest('article').querySelector('h3').textContent+' demo')
  inside.replaceChildren(v);modal.showModal();v.play().catch(()=>{})
})
renderLook()

})()
