import * as ResEdit from 'resedit';
import * as PELibrary from 'pe-library';
import fs from 'fs';
const exe=PELibrary.NtExecutable.from(fs.readFileSync('neu/neutralino-win_x64.exe'),{ignoreCert:true});
const res=PELibrary.NtExecutableResource.from(exe);
const ico=ResEdit.Data.IconFile.from(fs.readFileSync('icon.ico'));
const groups=ResEdit.Resource.IconGroupEntry.fromEntries(res.entries);
const gid=groups.length?groups[0].id:1, lang=groups.length?groups[0].lang:1033;
ResEdit.Resource.IconGroupEntry.replaceIconsForResource(res.entries,gid,lang,ico.icons.map(i=>i.data));
let vi=ResEdit.Resource.VersionInfo.fromEntries(res.entries);if(!vi.length)vi=[ResEdit.Resource.VersionInfo.createEmpty()];
{const v=vi[0];v.lang=1033;v.setFileVersion(2,18,1,0,1033);v.setProductVersion(2,18,1,0,1033);
 v.setStringValues({lang:1033,codepage:1200},{FileDescription:'One Pixel Less',ProductName:'One Pixel Less',OriginalFilename:'OnePixelLess.exe',InternalName:'OnePixelLess',CompanyName:'One Pixel Less'});v.outputToResourceEntries(res.entries)}
res.outputResource(exe);
fs.writeFileSync('OnePixelLess.exe',Buffer.from(exe.generate()));
console.log('groups',groups.length,'vi',vi.length);
