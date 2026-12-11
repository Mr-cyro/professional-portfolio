import {planBatch} from './planner.mjs';
import {sample} from './sample.mjs';
function verify(planBatch,sample) {
  let n=0;
  function check(v,name){if(!v)throw new Error(name);n++}
  const r=planBatch(sample);
  check(r.length===6,"one record per input");
  check(r[0].status==="analyst_review","high routes to review");
  check(r[1].status==="triage_planned","low routes to triage");
  check(r[2].status==="duplicate","duplicate");
  check(r[3].status==="conflict_review","conflicting duplicate");
  check(r[4].status==="triage_planned","medium triage");
  check(r[5].status==="quarantined"&&!Object.hasOwn(r[5],"alert_id"),"invalid redacted");
  check(planBatch([{alert_id:"LAB-005",kind:"identity",severity:"critical"}])[0].status==="analyst_review","critical review");
  check(planBatch([{...sample[0],unexpected:"synthetic"}])[0].status==="quarantined","unknown fields rejected");
  check(r.every(x=>!Object.hasOwn(x,"external_actions")||x.external_actions===0),"no external actions");
  check(JSON.stringify(planBatch(sample))===JSON.stringify(r),"deterministic replay");
  let bad=false;try{planBatch(null)}catch(e){bad=e instanceof TypeError}check(bad,"reject nonarray");
  return n;
}
console.log(`PASS: ${verify(planBatch,sample)} checks`);
