from pathlib import Path
import pandas as pd, json
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/"dataset"; O=ROOT/"outputs"; O.mkdir(exist_ok=True)
def load(n): return pd.read_csv(D/n)
files,lnk,usb,events=map(load,["file_metadata.csv","lnk_records.csv","usb_history.csv","security_events.csv"])
rows=[]
for _,r in files.iterrows():
    rows += [
      {"timestamp_utc":r.created_utc,"source":"File metadata","event":f"File created: {r.file_name}","detail":r.path},
      {"timestamp_utc":r.modified_utc,"source":"File metadata","event":f"File modified: {r.file_name}","detail":r.path}]
for _,r in lnk.iterrows():
    rows.append({"timestamp_utc":r.recorded_utc,"source":"Synthetic LNK record","event":"Shortcut reference: Project_Orion.xlsx","detail":r.target_path})
for _,r in usb.iterrows():
    rows += [
      {"timestamp_utc":r.first_seen_utc,"source":"Synthetic USB record","event":f"Device first seen: {r.friendly_name}","detail":r.device_id},
      {"timestamp_utc":r.last_seen_utc,"source":"Synthetic USB record","event":f"Device last seen: {r.friendly_name}","detail":r.device_id}]
for _,r in events.iterrows():
    rows.append({"timestamp_utc":r.timestamp_utc,"source":"Synthetic security event","event":r.event_type,"detail":f"{r.user}: {r.details}"})
tl=pd.DataFrame(rows)
tl["timestamp_utc"]=pd.to_datetime(tl.timestamp_utc,utc=True)
tl=tl.sort_values("timestamp_utc")
tl["timestamp_utc"]=tl.timestamp_utc.dt.strftime("%Y-%m-%dT%H:%M:%SZ")
tl.to_csv(O/"timeline.csv",index=False)
target=lnk[lnk.target_path.str.endswith("Project_Orion.xlsx",na=False)]
usbtime=pd.to_datetime(usb.first_seen_utc,utc=True)
corr=[]
for _,l in target.iterrows():
 for i,u in usb.iterrows():
  delta=abs((pd.to_datetime(u.first_seen_utc,utc=True)-pd.to_datetime(l.recorded_utc,utc=True)).total_seconds())/60
  corr.append({"target_file":"Project_Orion.xlsx","lnk_record_id":l.record_id,"lnk_time_utc":l.recorded_utc,
   "usb_device_id":u.device_id,"usb_first_seen_utc":u.first_seen_utc,"absolute_time_difference_minutes":delta,
   "interpretation":"Temporal proximity only; does not prove file copying."})
pd.DataFrame(corr).to_csv(O/"correlation.csv",index=False)
findings=[
 {"id":"F-01","observation":"Synthetic file metadata lists Project_Orion.xlsx modified at 09:42 UTC.",
  "interpretation":"The training dataset represents the workbook as modified at that time.",
  "limitation":"Not evidence from a real Windows endpoint."},
 {"id":"F-02","observation":"Synthetic LNK row references the workbook at 09:44 UTC.",
  "interpretation":"In a real case, a validated LNK artifact may support file-interaction analysis.",
  "limitation":"CSV training row, not a native binary LNK; does not prove a person opened it."},
 {"id":"F-03","observation":"Synthetic USB row records a device first seen at 09:50 UTC.",
  "interpretation":"The record is six minutes after the shortcut-reference time.",
  "limitation":"Does not prove the workbook was copied."}]
(O/"findings.json").write_text(json.dumps(findings,indent=2),encoding="utf-8")
(O/"analysis_summary.json").write_text(json.dumps({
 "case_id":"DF-WIN-SIM-001","dataset_type":"synthetic_training_data","timeline_events":len(tl),
 "target_lnk_references":len(target),"usb_records":len(usb),
 "real_windows_image_examined":False,"native_evtx_registry_lnk_parsing":False,
 "conclusion":"Temporal correlation only; no proof of file copying."},indent=2),encoding="utf-8")
print(f"Timeline events: {len(tl)}")
print(f"Target shortcut references: {len(target)}")
print(f"USB records: {len(usb)}")
print(f"Time gap: {corr[0]['absolute_time_difference_minutes']:.0f} minutes")
