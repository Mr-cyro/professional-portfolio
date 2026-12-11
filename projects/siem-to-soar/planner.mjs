function planBatch(alerts) {
  if (!Array.isArray(alerts)) throw new TypeError("Expected array");
  const seen = new Map(), records = [];
  for (const a of alerts) {
    if (!a || typeof a !== "object" || Array.isArray(a) ||
        Object.keys(a).sort().join(",") !== "alert_id,kind,severity" ||
        typeof a.alert_id !== "string" || !/^LAB-[0-9]{3}$/.test(a.alert_id) ||
        !["identity","endpoint","network"].includes(a.kind) ||
        !["low","medium","high","critical"].includes(a.severity)) {
      records.push({status:"quarantined",reason:"invalid schema"}); continue;
    }
    const signature = a.kind + ":" + a.severity;
    if (seen.has(a.alert_id)) {
      records.push({alert_id:a.alert_id,status:seen.get(a.alert_id)===signature?"duplicate":"conflict_review"});
      continue;
    }
    seen.set(a.alert_id,signature);
    records.push({alert_id:a.alert_id,kind:a.kind,severity:a.severity,
      status:["high","critical"].includes(a.severity)?"analyst_review":"triage_planned",
      proposed_steps:["preserve_reference","open_case","assign_owner"],
      external_actions:0});
  }
  return records;
}
export { planBatch };
