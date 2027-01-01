const{chromium}=require('playwright');const fs=require('fs');const[,,h,dir,list]=process.argv;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:+h}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+process.cwd()+'/v3b.html?h='+h);await p.evaluate(()=>ready);fs.mkdirSync(dir,{recursive:true});
let fs_;if(list.includes('/')){const[i,n]=list.split('/').map(Number);const N=Math.round(await p.evaluate(()=>DUR)*30);fs_=[];for(let k=i;k<N;k+=n)fs_.push([k,k/30])}else fs_=list.split(',').map(x=>[x,+x]);
for(const[k,v]of fs_){await p.evaluate(v=>draw(v),v);await p.screenshot({path:`${dir}/${String(k).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}await b.close()})()
