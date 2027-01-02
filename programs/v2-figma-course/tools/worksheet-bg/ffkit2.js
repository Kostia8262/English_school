// ffkit — збірка аркушів A4 (794×1123) з опису. Запуск і типи блоків: .claude/skills/english-school-figma-lesson/references/worksheets-color.md
// Функцію вставляють у use_figma цілком, разом із specs. Копія лежить і на сторінці 530:2 (getSharedPluginData('ffkit','lib')), але без шрифту Inter для ①–⑳.
async function lib(figma, pageId, secName, secY, specs, x0){
 const page=await figma.getNodeByIdAsync(pageId); await figma.setCurrentPageAsync(page);
 await Promise.all([...['Medium','SemiBold','Bold','ExtraBold','Black'].map(s=>figma.loadFontAsync({family:'Nunito',style:s})),...['Medium','Semi Bold','Bold','Extra Bold','Black'].map(s=>figma.loadFontAsync({family:'Inter',style:s}))]);
 const C0={a:'4338CA',t:'E6E6FD',z:'F7F7FF',m:'A9A6EE',x:'1F2937',s:'4B5563'},C1={a:'1F2937',t:'EDEEF1',z:'F8F8F9',m:'B9BDC6',x:'1F2937',s:'4B5563'};const TH={g:{a:'0E7C6B',t:'DDF3EC',z:'F2FAF7',m:'9AD0C1',x:'1F2937',s:'4B5563'},o:{a:'C2410C',t:'FFE6DA',z:'FFF7F3',m:'EFB08F',x:'1F2937',s:'4B5563'},v:C0};let C=C0,K=1,FM='Nunito';const FN=w=>({family:FM,style:FM==='Inter'?w.replace('SemiBold','Semi Bold').replace('ExtraBold','Extra Bold'):w});
 const F=h=>[{type:'SOLID',color:{r:parseInt(h.slice(0,2),16)/255,g:parseInt(h.slice(2,4),16)/255,b:parseInt(h.slice(4,6),16)/255}}];
 const T=(p,str,o={})=>{let s='',b=[];String(str).split('**').forEach((q,i)=>{if(i%2)b.push([s.length,s.length+q.length]);s+=q});
  const t=figma.createText();t.fontName=FN(o.w||'Medium');t.characters=s;t.fontSize=(o.z||14)*K;t.fills=F(o.c||C.x);t.lineHeight={unit:'PERCENT',value:o.lh||134};
  if(o.ls)t.letterSpacing={unit:'PERCENT',value:o.ls};if(o.al)t.textAlignHorizontal=o.al;
  b.forEach(([i,j])=>{if(j>i){t.setRangeFontName(i,j,FN('ExtraBold'));if(!o.nb)t.setRangeFills(i,j,F(o.bc||C.a))}});
  for(let i=0;i<s.length;i++)if(/[①-⑳→✓×♪○✗←↓★]/.test(s[i]))t.setRangeFontName(i,i+1,{family:'Inter',style:'Bold'});
  p.appendChild(t);if(!o.hug){t.textAutoResize='HEIGHT';t.layoutSizingHorizontal='FILL'}return t};
 const A=(p,d,o={})=>{const f=figma.createAutoLayout(d);f.fills=[];f.name=o.name||'Блок';const{fill,...r}=o;p.appendChild(f);f.set(r);if(fill!==false)f.layoutSizingHorizontal='FILL';return f};
 const pad=(f,v,h)=>{f.paddingTop=f.paddingBottom=v;f.paddingLeft=f.paddingRight=h;return f};
 const lines=(p,n,g)=>{for(let i=0;i<n;i++){const l=A(p,'VERTICAL',{name:'Лінія'});l.paddingTop=g||24;const r=figma.createRectangle();l.appendChild(r);r.resize(10,1);r.fills=F(C.m);r.layoutSizingHorizontal='FILL'}};
 const list=(p,arr,o)=>{const L=A(p,'VERTICAL',{name:'Пункти',itemSpacing:o.g||6});arr.forEach((q,i)=>{const r=A(L,'HORIZONTAL',{name:'Пункт',itemSpacing:7});
   if(o.check){const c=figma.createFrame();r.appendChild(c);c.resize(14,14);c.fills=[];c.strokes=F(C.a);c.strokeWeight=1.5;c.cornerRadius=4}
   else T(r,o.abc?'abcdefghijkl'[i]+')':(o.from||1)+i+'.',{hug:1,w:'ExtraBold',c:C.a,z:o.z||13.5});
   T(r,q,{z:o.z||13.5})});return L};
 const R={
  head:(p,b)=>{const r=A(p,'HORIZONTAL',{name:'Шапка'});T(r,b.l,{z:11,w:'ExtraBold',c:C.a,ls:3});T(r,b.r,{z:11,w:'ExtraBold',c:C.s,ls:3,al:'RIGHT'})},
  lab:(p,b)=>T(p,b.t,{z:12,w:'ExtraBold',c:C.a,ls:3}),
  p:(p,b)=>T(p,b.t,{z:b.z||14,w:b.w,c:b.s?C.s:C.x,lh:b.lh}),
  lines:(p,b)=>lines(p,b.n,b.g),
  table:(p,b)=>{const W=(p.width>300?p.width-(p.paddingLeft||0)-(p.paddingRight||0):704);const f=A(p,'VERTICAL',{name:'Таблиця'});f.cornerRadius=12;f.clipsContent=true;f.strokes=F(C.m);f.strokeWeight=1;
   b.rows.forEach((row,i)=>{const h=i===0&&b.head!==0;const r=A(f,'HORIZONTAL',{name:'Рядок'});r.counterAxisAlignItems=b.top?'MIN':'CENTER';r.fills=F(h?C.t:(i%2?'FFFFFF':C.z));
    row.forEach((c,j)=>{const q=A(r,'VERTICAL',{name:'Комірка',fill:false});pad(q,b.v||7,10);q.resize(Math.round(W*b.w[j]),20);q.layoutSizingHorizontal='FIXED';q.layoutSizingVertical='HUG';T(q,c,h?{z:(b.z||13.5)-1,w:'ExtraBold',c:C.a}:{z:b.z||13.5,w:(j===0&&b.b0)?'ExtraBold':'Medium'})})})},
  task:(p,b)=>{const g=A(p,'VERTICAL',{name:'Завдання '+b.n,itemSpacing:7});const r=A(g,'HORIZONTAL',{name:'Заголовок завдання',itemSpacing:9});r.counterAxisAlignItems='CENTER';
   const c=A(r,'HORIZONTAL',{name:'Номер',fill:false});c.resize(25,25);c.layoutSizingHorizontal='FIXED';c.layoutSizingVertical='FIXED';c.primaryAxisAlignItems='CENTER';c.counterAxisAlignItems='CENTER';c.cornerRadius=13;c.fills=F(C.a);T(c,b.n,{hug:1,z:13,w:'Black',c:'FFFFFF'});
   const q=A(r,'VERTICAL',{name:'Назва'});T(q,b.t,{z:15,w:'ExtraBold',lh:120});if(b.s)T(q,b.s,{z:12,c:C.s,lh:125});(b.in||[]).forEach(x=>R[x.k](g,x))},
  items:(p,b)=>{const n=b.cols||1;if(n===1)return list(p,b.a,b);const r=A(p,'HORIZONTAL',{name:'Колонки',itemSpacing:20});const k=Math.ceil(b.a.length/n);for(let i=0;i<n;i++)list(r,b.a.slice(i*k,i*k+k),{...b,from:1+i*k})},
  chips:(p,b)=>{const r=A(p,'HORIZONTAL',{name:'Слова',itemSpacing:7});r.layoutWrap='WRAP';r.counterAxisSpacing=7;b.a.forEach(w=>{const c=A(r,'HORIZONTAL',{name:'Слово',fill:false});pad(c,4,11);c.cornerRadius=14;c.fills=F(C.t);T(c,w,{hug:1,z:13,w:'Bold'})})},
  box:(p,b)=>{const f=A(p,'VERTICAL',{name:'Підказка',itemSpacing:5});pad(f,10,14);f.cornerRadius=14;f.fills=F(C.t);b.a.forEach(x=>typeof x==='string'?T(f,x,{z:b.z||13.5}):R[x.k](f,x))},
  chal:(p,b)=>{const f=A(p,'VERTICAL',{name:'Виклик',itemSpacing:4});pad(f,10,14);f.cornerRadius=14;f.strokes=F(C.a);f.strokeWeight=1.5;f.dashPattern=[6,5];T(f,b.h||'C · ВИКЛИК',{z:11.5,w:'ExtraBold',c:C.a,ls:3});T(f,b.t,{z:13.5});if(b.n)lines(f,b.n,b.g||22)},
  two:(p,b)=>{const r=A(p,'HORIZONTAL',{name:'Дві колонки',itemSpacing:16});[b.l,b.r].forEach(z=>{const c=A(r,'VERTICAL',{name:'Колонка',itemSpacing:7});z.forEach(x=>R[x.k](c,x))})},
  grid:(p,b)=>{const r=A(p,'HORIZONTAL',{name:'Поля',itemSpacing:10});r.layoutWrap='WRAP';r.counterAxisSpacing=10;const w=(704-10*(b.cols-1))/b.cols;b.a.forEach(t=>{const c=A(r,'VERTICAL',{name:'Поле',fill:false});pad(c,8,10);c.cornerRadius=12;c.strokes=F(C.m);c.resize(w,b.h);c.layoutSizingHorizontal='FIXED';c.layoutSizingVertical='FIXED';T(c,t,{z:12.5,w:'Bold',c:C.a})})}
 };
 let sec=page.children.find(s=>s.type==='SECTION'&&s.name===secName);if(!sec){sec=figma.createSection();page.appendChild(sec);sec.name=secName;sec.x=0;sec.y=secY;sec.fills=F('F1F1FB')}
 const out=[];let i=0;
 for(const s of specs){const old=sec.children.find(n=>n.name===s.name);if(old)old.remove();
  C=s.bw?C1:TH[s.th||'v'];K=s.K||1;FM=s.bw&&s.inter?'Inter':'Nunito';
  if(s.src){const o=await figma.getNodeByIdAsync(s.src);const f=o.clone();sec.appendChild(f);f.name=s.name;f.x=s.x;f.y=100;const g=n=>f.children.find(c=>c.name===n);const pn=g('Панель під текст');g('Контент').remove();
   const c=figma.createAutoLayout('VERTICAL');f.insertChild(f.children.indexOf(pn)+1,c);c.name='Контент';c.fills=[];c.itemSpacing=s.gap||11;c.paddingLeft=c.paddingRight=20;c.paddingTop=40;c.paddingBottom=18;c.resize(pn.width,100);c.layoutSizingHorizontal='FIXED';c.layoutSizingVertical='HUG';
   s.b.forEach(x=>R[x.k](c,x));const h0=Math.round(c.height);if(c.height<pn.height)c.itemSpacing=Math.min(24,c.itemSpacing+(pn.height-c.height)/(c.children.length-1));let k=1;if(c.height>pn.height){k=pn.height/c.height;c.rescale(k)}
   c.x=pn.x+(pn.width-c.width)/2;c.y=pn.y;const t=g('Заголовок').children[0];await figma.loadFontAsync(t.fontName);t.characters=s.title;out.push([s.name,f.id,'',h0,+k.toFixed(2),Math.round(pn.height)]);continue}
  const f=figma.createFrame();sec.appendChild(f);f.name=s.name;f.resize(794,1123);f.x=s.x!==undefined?s.x:60+(x0+i++)*854;f.y=s.x!==undefined?100:60;f.fills=F('FFFFFF');f.clipsContent=true;let bg,pn;
  if(!s.bw){bg=figma.createRectangle();f.appendChild(bg);bg.name='Фон · Magnific';bg.resize(794,1123);bg.fills=F('C9C6F5');pn=figma.createRectangle();f.appendChild(pn);pn.name='Панель під текст';pn.fills=F('FFFFFF');pn.cornerRadius=24}
  const c=figma.createAutoLayout('VERTICAL');f.appendChild(c);c.name='Контент';c.fills=[];c.itemSpacing=s.gap||11;c.paddingLeft=c.paddingRight=20;c.paddingTop=s.bw?0:38;c.paddingBottom=s.bw?0:18;c.resize(744,100);c.layoutSizingHorizontal='FIXED';c.layoutSizingVertical='HUG';
  s.b.forEach(x=>R[x.k](c,x));const max=s.bw?1123-70:1123-44-(s.top||(s.bw?165:230));
  if(c.height<max-90&&!s.bw)c.itemSpacing=Math.min(20,c.itemSpacing+(max-90-c.height)/(c.children.length-1));
  const h0=Math.round(c.height);let k=1;if(c.height>max){k=max/c.height;c.rescale(k)}
  c.x=(794-c.width)/2;c.y=s.bw?35:1123-44-c.height;
  if(!s.bw){pn.resize(746,c.height);pn.x=24;pn.y=c.y;const t=figma.createAutoLayout('HORIZONTAL');f.appendChild(t);t.name='Заголовок';t.fills=F(C.a);t.cornerRadius=20;pad(t,8,24);T(t,s.title,{hug:1,z:28,w:'Black',c:'FFFFFF',lh:120});t.x=44;t.y=c.y-26}
  out.push([s.name,f.id,bg?bg.id:'',h0,+k.toFixed(2),Math.round(c.y)])}
 const mx=Math.max(...sec.children.map(n=>n.x+n.width)),my=Math.max(...sec.children.map(n=>n.y+n.height));sec.resizeWithoutConstraints(mx+(my>1190?80:60),my>1190?1323:1243);return out}
