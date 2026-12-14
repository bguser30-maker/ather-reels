const fs=require('fs');
const vm=require('vm');
const html=fs.readFileSync('index.html','utf8');
const m=html.match(/<script>([\s\S]*?)<\/script>/);
if(!m){console.log('NO_SCRIPT');process.exit(1);}
try{ new vm.Script(m[1]); console.log('SYNTAX_OK'); }
catch(e){ console.log('SYNTAX_FAIL', e.message); process.exit(1); }
