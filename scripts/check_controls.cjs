const fs=require('fs'),h=fs.readFileSync('docs/index.html','utf8'),nodes={},assert=require('node:assert/strict')
class El {constructor(t){this.tag=t;this.value=-1;this.children=[];this.attrs={}}appendChild(c){this.children.push(c)}setAttribute(k,v){this.attrs[k]=v}addEventListener(k,f){this[k]=f}closest(){return null}set textContent(v){this.txt=v;this.children=[]}get textContent(){return this.txt}}
for(let m of h.matchAll(/ id="(.*?)"/g))nodes[m[1]]=new El('host')
nodes['visual-data'].textContent=h.split('id="visual-data">')[1].split('</script>')[0]
const D=JSON.parse(nodes['visual-data'].textContent)
const document={getElementById:k=>nodes[k],createElementNS:(ns,t)=>new El(t)}
require('vm').runInNewContext(h.split('<script>')[1].split('</script>')[0],{document},{timeout:3000})
for(let i=1;i<=8;i++)assert(nodes['chart'+i].children[0].children.filter(x=>x.pointermove).length>0)
for(let x of [-1,0,1])for(let y of [-1,0,1]){
 nodes.scatterExplicit.value=nodes.explorerHistory.value=x
 nodes.scatterCollab.value=nodes.explorerCollab.value=y
 nodes.scatterCollab.change();nodes.explorerCollab.change()
 let r=D.explorer.find(row=>row.history==x&&row.collab==y)
 for(let v of [r.n.toLocaleString('en-US'),r.mean.toFixed(2),(r.popular20_rate*100).toFixed(2)])assert(nodes.exploreStats.innerHTML.includes(v))
 assert.equal(nodes.chart2.children[0].children.filter(x=>x.pointermove).length,D.scatter_sample.filter(row=>(x==-1||row.explicit_01==x)&&(y==-1||row.collab_01==y)).length)
}
console.log('Eight SVG views and all 18 filter combinations passed in a simulated DOM.')
