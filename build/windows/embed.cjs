// Intègre resources.neu dans OnePixelLess.exe (même méthode que « neu build --embed-resources »)
const {inject}=require('postject');const fs=require('fs');
(async()=>{await inject('OnePixelLess.exe','NEUTRALINOJS_RESOURCES_NEU',fs.readFileSync('resources.neu'),{overwrite:true,sentinelFuse:'POSTJECT_SENTINEL_fce680ab2cc467b6e072b8b5df1996b2'});console.log('embed ok')})().catch(e=>{console.error(e);process.exit(1)});
