
const theme=document.querySelector('#mode');
function setNight(on){
 if(on)document.body.classList.add('loaded');
 document.body.classList.toggle('night',on);
 theme.setAttribute('aria-pressed',String(on));
 document.querySelector('meta[name="theme-color"]').content=on?'#091628':'#ace3ff';
}
try{setNight(localStorage.getItem('mid:night')==='yes')}catch{}
theme.addEventListener('click',()=>{const on=!document.body.classList.contains('night');setNight(on);try{localStorage.setItem('mid:night',on?'yes':'no')}catch{}});

for(const [button,id] of [['readLicence','licence'],['help','instructions'],['verify','checker']]){
 const dialog=document.getElementById(id);
 const link=document.getElementById(button);
 if(!dialog.showModal)continue;
 link.setAttribute('aria-haspopup','dialog');
 link.addEventListener('click',event=>{
   event.preventDefault();
   dialog.showModal();
   dialog.querySelector('.licenceText').scrollTop=0;
 });
 dialog.addEventListener('click',event=>{
   if(event.target!==dialog)return;
   const rect=dialog.getBoundingClientRect();
   if(event.clientX<rect.left||event.clientX>rect.right||event.clientY<rect.top||event.clientY>rect.bottom)dialog.close();
 });
}
const packages=/*RELEASE_DATA*/[];
const file=document.getElementById('file'), result=document.getElementById('result');
function show(state,message){result.dataset.state=state;result.textContent=message}
file.addEventListener('change',async()=>{
 const item=file.files[0];
 if(!item)return;
 file.value='';
 const expected=packages.find(x=>x.bytes===item.size);
 if(!expected)return show('bad','Size mismatch. Choose the complete installer or the original outer ZIP. Do not run an unexpected file.');
 if(!globalThis.crypto?.subtle)return show('bad','Open this site over HTTPS or compare the checksums manually.');
 file.disabled=true;
 show('pending','Checking '+expected.name+'…');
 try{
  const raw=await crypto.subtle.digest('SHA-256',await item.arrayBuffer());
  const actual=Array.from(new Uint8Array(raw),n=>n.toString(16).padStart(2,'0')).join('');
  if(actual===expected.sha256)show('ok','SHA-256 matches '+expected.name+'. This confirms a file match only.');
  else show('bad','Checksum mismatch. Do not run this file. Download it again from the official page.');
 }catch{show('bad','Could not read the file. Compare its SHA-256 manually.')}
 finally{file.disabled=false}
});
