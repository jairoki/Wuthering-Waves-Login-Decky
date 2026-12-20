const name = "Wuthering Waves Login Decky";
const loader = window.__DECKY_SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED_deckyLoaderAPIInit;
let api;
try { api = loader.connect(2,name); } catch { api = loader.connect(1,name); }
const status = api.callable("status"), toggle = api.callable("set_enabled");
const R = SP_REACT, h = R.createElement;
const ko = (window.LocalizationManager?.m_strLanguage || navigator.language).startsWith("ko");
const t = (a,b) => ko ? a : b;
const labels = {
 idle:t("명조 실행 대기 중","Waiting for the game"),
 waiting:t("팝업 대기 중","Waiting for a dialog"),
 adjusted:t("중앙으로 이동했어","Dialog adjusted"),
 centered:t("화면 중앙에 표시 중","Centered"),
 off:t("자동 조정 꺼짐","Disabled"),
 legacy:t("기존 wuwa-dialog 서비스가 실행 중이라 대기 중","Paused while wuwa-dialog runs"),
 missing:t("X11 도구가 필요해. README를 확인해 줘","Missing X11 tools. See README"),
 display:t("게임 화면을 찾지 못했어","Display unavailable"),
 error:t("창 확인 실패 · 재시도 중","Window check failed · retrying")
};
function Panel(){
 const [data,set] = R.useState(null);
 R.useEffect(()=>{
   let live=true;
   const poll=()=>status().then(d=>{if(live)set(d)}).catch(()=>{if(live)set({state:"error"})});
   poll();
   const id=setInterval(poll,2500);
   return ()=>{live=false;clearInterval(id)};
 },[]);
 const row=(child)=>h(DFL.PanelSectionRow,null,child);
 return h(DFL.PanelSection,{title:t("로그인 창","Login dialog")},
  row(h("div",{style:{fontSize:14,padding:"6px 0",lineHeight:1.5}},labels[data?.state] || "…")),
  typeof data?.enabled==="boolean" && row(h(DFL.DialogButton,{
   style:{width:"100%"},onClick:()=>toggle(!data.enabled).then(set).catch(()=>set({state:"error"}))
  },data.enabled?t("자동 조정 끄기","Disable auto-center"):t("자동 조정 켜기","Enable auto-center"))),
  row(h("div",{style:{fontSize:13,opacity:0.8,marginTop:10}},
    t("이번 세션 조정 횟수 · ","Adjustments this session · ")+(data?.count??0))),
  row(h("div",{style:{fontSize:12,marginTop:10}},t("Steam판 전용 · 로그인은 직접 해 줘","Steam version only · Sign in manually")))
 );
}
export default () => ({name, titleView:h("div",{style:{fontSize:14}},name),content:h(Panel),
 icon:h("svg",{viewBox:"0 0 24 24",width:20,height:20,fill:"none",stroke:"currentColor",strokeWidth:2},
 h("path",{d:"M3 9V4h5m8 0h5v5M3 15v5h5m8 0h5v-5M2 13q5-6 10-1t10-1"}))});
