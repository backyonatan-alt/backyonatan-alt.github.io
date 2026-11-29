var c=require('./core.js');
['A','B','C'].forEach(function(s){
  var g=c.build(s); console.log('\nSTATE',s);
  c.INNER.forEach(function(k){
    var t=g.inner[k], row=[];
    c.GATES_IN.forEach(function(gt){var p=c.fromGate(g,gt,function(a){return a===t;}); row.push(p?Math.round(c.sum(p)-t.len):'--');});
    var lp=c.after(g,t,function(a){return a===t;});
    console.log(k,t.a+'>'+t.b,'from',c.GATES_IN.join(','),':',row.join(' '),'| loop',lp?Math.round(c.sum(lp)):'none', lp?lp.map(function(a){return a.b}).join('>'):'');
  });
});
