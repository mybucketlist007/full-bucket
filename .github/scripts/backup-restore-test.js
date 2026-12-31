const fs=require('node:fs');
const vm=require('node:vm');
const html=fs.readFileSync('index.html','utf8');
function extract(name){
 const start=html.indexOf('function '+name+'(');
 if(start<0)throw Error('Missing '+name);
 const open=html.indexOf('{',start);let depth=0,quote='',escape=false;
 for(let i=open;i<html.length;i++){
  const c=html[i];
  if(quote){if(escape)escape=false;else if(c==='\\')escape=true;else if(c===quote)quote='';continue}
  if(c==='"'||c==="'"||c==='\`'){quote=c;continue}
  if(c==='{')depth++;
  else if(c==='}'&&--depth===0)return html.slice(start,i+1);
 }
 throw Error('Unclosed '+name);
}
const keys=['full-bucket-my-plans-preview-v1','full-bucket-flight-log-v1','full-bucket-drive-log-v1','full-bucket-dashboard-slots-v1'];
const data=new Map([[keys[0],'["old-plan"]'],[keys[1],'["old-flight"]'],[keys[2],'["old-drive"]']]);
let failKey=null;
const localStorage={getItem:k=>data.has(k)?data.get(k):null,setItem:(k,v)=>{if(k===failKey)throw Error('quota exceeded');data.set(k,String(v))},removeItem:k=>data.delete(k)};
const sandbox={localStorage,console:{error(){}},MY_PLANS_STORAGE_KEY:keys[0],FLIGHT_LOG_STORAGE_KEY:keys[1],DRIVE_LOG_STORAGE_KEY:keys[2],DASHBOARD_KEY:keys[3]};
vm.runInNewContext(['validateBackupData','rollbackBackupStorageSections','applyBackupStorageSections'].map(extract).join('\n'),sandbox);
const assert=(v,m)=>{if(!v)throw Error(m)};
const backup={format:'full-bucket-backup',version:3,collections:[],items:[],visits:[],myPlans:['new-plan'],flightLog:['new-flight'],driveLog:['new-drive'],dashboardSlots:[null,'stats']};
assert(sandbox.validateBackupData(backup),'current backup rejected');
const changes=sandbox.applyBackupStorageSections(backup);
assert(JSON.parse(data.get(keys[0]))[0]==='new-plan','My Plans restore failed');
assert(JSON.parse(data.get(keys[1]))[0]==='new-flight','Flight restore failed');
assert(JSON.parse(data.get(keys[2]))[0]==='new-drive','Drive restore failed');
sandbox.rollbackBackupStorageSections(changes);
assert(JSON.parse(data.get(keys[0]))[0]==='old-plan','My Plans rollback failed');
assert(JSON.parse(data.get(keys[1]))[0]==='old-flight','Flight rollback failed');
assert(JSON.parse(data.get(keys[2]))[0]==='old-drive','Drive rollback failed');
assert(sandbox.validateBackupData({format:'full-bucket-backup',collections:[],items:[],visits:[]}),'legacy backup rejected');
failKey=keys[2];let failed=false;try{sandbox.applyBackupStorageSections(backup)}catch{failed=true}
assert(failed,'quota failure was not caught');
assert(JSON.parse(data.get(keys[0]))[0]==='old-plan','partial restore did not roll back plans');
assert(JSON.parse(data.get(keys[1]))[0]==='old-flight','partial restore did not roll back flights');
assert(JSON.parse(data.get(keys[2]))[0]==='old-drive','failed drive write changed data');
console.log('BACKUP/RESTORE TEST PASSED: current and legacy formats, all log sections, rollback, and simulated storage-quota failure.');
