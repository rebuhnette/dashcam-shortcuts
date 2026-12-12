#!/usr/bin/env python3
"""Erzeugt die unsignierten Dashcam-Kurzbefehle (.shortcut) / Generates the unsigned dashcam shortcuts.

Aufruf / Usage:  python3 generate.py [Zielordner/output folder, Standard/default: src]
Danach auf einem Mac signieren / Then sign on a Mac:  ./signieren.command
"""
import plistlib, uuid, os, sys, json
OUT=sys.argv[1] if len(sys.argv)>1 else "src"
CAM="http://192.168.0.1"
def U(): return str(uuid.uuid4()).upper()
def out(u,name): return {"Type":"ActionOutput","OutputUUID":u,"OutputName":name}
def att(ref): return {"Value":ref,"WFSerializationType":"WFTextTokenAttachment"}
def txt(parts):
    s="";a={}
    for p in parts:
        if isinstance(p,str): s+=p
        else: a["{%d, 1}"%len(s)]=p; s+="￼"
    return {"Value":{"string":s,"attachmentsByRange":a},"WFSerializationType":"WFTextTokenString"}
def act(i,**p): return {"WFWorkflowActionIdentifier":"is.workflow.actions."+i,"WFWorkflowActionParameters":p}
REPEAT={"Type":"Variable","VariableName":"Repeat Item"}
def get(urlparts,u): return act("downloadurl",UUID=u,WFURL=txt(urlparts),WFHTTPMethod="GET",ShowHeaders=False)
def todict(src,u): return act("detect.dictionary",UUID=u,WFInput=att(out(src,"Contents of URL")))
def key(src,k,u,srcname="Dictionary"): return act("getvalueforkey",UUID=u,WFInput=att(out(src,srcname)),WFDictionaryKey=k,WFGetDictionaryValueType="Value")
def comment(t): return act("comment",WFCommentActionText=t)
def wf(actions,color,glyph):
    return {"WFWorkflowActions":actions,"WFWorkflowClientVersion":"2302.0.4","WFWorkflowMinimumClientVersion":900,
      "WFWorkflowMinimumClientVersionString":"900","WFWorkflowIcon":{"WFWorkflowIconStartColor":color,"WFWorkflowIconGlyphNumber":glyph},
      "WFWorkflowImportQuestions":[],"WFWorkflowInputContentItemClasses":["WFStringContentItem"],"WFWorkflowTypes":[],
      "WFWorkflowOutputContentItemClasses":[],"WFQuickActionSurfaces":[],"WFWorkflowHasShortcutInputVariables":False}
NOTE="Voraussetzung: iPhone ist mit dem WLAN der Dashcam verbunden (Kamera-Adresse 192.168.0.1)."
sh={}
# 1 Status
a,b,c,d,e,f=[U() for _ in range(6)]
k=[U() for _ in range(4)]
sh["Dashcam Status"]=wf([comment(NOTE),
 get([CAM+"/app/getproductinfo"],a), todict(a,b), key(b,"info.model",k[0]),
 get([CAM+"/app/getdeviceattr"],c), todict(c,d), key(d,"info.softver",k[1]),
 get([CAM+"/app/getsdinfo"],e), todict(e,f), key(f,"info.free",k[2]), key(f,"info.total",k[3]),
 act("showresult",Text=txt(["Modell: ",out(k[0],"Dictionary Value"),"\nFirmware: ",out(k[1],"Dictionary Value"),
   "\nSD-Karte frei: ",out(k[2],"Dictionary Value")," MiB von ",out(k[3],"Dictionary Value")," MiB"]))],463140863,59511)
# 2/3 Live
for name,ch in (("Dashcam Live vorne","12"),("Dashcam Live hinten","13")):
    sh[name]=wf([comment(NOTE+" Benötigt die App VLC. Falls kein Bild kommt: in VLC unter Einstellungen RTSP über TCP aktivieren."),
     act("openurl",WFInput=txt(["vlc-x-callback://x-callback-url/stream?url=rtsp%3A%2F%2F192.168.0.1%3A554%2Flivestream%2F"+ch]))],4282601983,59458)
# 4 Clips laden
L,C,G,D,I,FI,FL=[U() for _ in range(7)]
g1,g2=U(),U(); N=U(); CH=U(); DL=U()
sh["Dashcam Clips laden"]=wf([comment(NOTE+" Ordner: event = Ereignis-Clips, loop = Daueraufnahme, emr = Notfall/manuell gesperrt. Gespeichert wird in iCloud Drive > Kurzbefehle > Dashcam. Große 4K-Dateien brauchen Zeit, iPhone dabei entsperrt lassen."),
 act("list",UUID=L,WFItems=["event","loop","emr"]),
 act("choosefromlist",UUID=C,WFInput=att(out(L,"List")),WFChooseFromListActionPrompt="Welcher Ordner?"),
 get([CAM+"/app/getfilelist?folder=",out(C,"Chosen Item"),"&start=0&end=99"],G),
 todict(G,D), key(D,"info",I),
 act("getitemfromlist",UUID=FI,WFInput=att(out(I,"Dictionary Value")),WFItemSpecifier="First Item"),
 key(FI,"files",FL,"Item from List"),
 act("repeat.each",WFInput=att(out(FL,"Dictionary Value")),GroupingIdentifier=g1,WFControlFlowMode=0),
 act("getvalueforkey",UUID=N,WFInput=att(REPEAT),WFDictionaryKey="name",WFGetDictionaryValueType="Value"),
 act("appendvariable",WFVariableName="Dateien",WFInput=att(out(N,"Dictionary Value"))),
 act("repeat.each",GroupingIdentifier=g1,WFControlFlowMode=2,UUID=U()),
 act("choosefromlist",UUID=CH,WFInput=att({"Type":"Variable","VariableName":"Dateien"}),WFChooseFromListActionSelectMultiple=True,WFChooseFromListActionPrompt="Welche Clips laden?"),
 act("repeat.each",WFInput=att(out(CH,"Chosen Item")),GroupingIdentifier=g2,WFControlFlowMode=0),
 act("downloadurl",UUID=DL,WFURL=txt([CAM+"/",REPEAT]),WFHTTPMethod="GET",ShowHeaders=False),
 act("documentpicker.save",WFInput=att(out(DL,"Contents of URL")),WFAskWhereToSave=False,WFFileDestinationPath="Dashcam/",WFSaveFileOverwrite=False),
 act("repeat.each",GroupingIdentifier=g2,WFControlFlowMode=2,UUID=U()),
 act("notification",WFNotificationActionTitle="Dashcam",WFNotificationActionBody="Download fertig")],4251333119,59780)
# 6 Befehl
Q,R2=U(),U()
sh["Dashcam Befehl"]=wf([comment(NOTE+" Sendet einen beliebigen /app/-Befehl und zeigt die Antwort. Nützlich: getparamitems?param=all (alle Einstellungen und erlaubte Werte), getparamvalue?param=all (aktuelle Werte), getmediainfo, getsdinfo."),
 act("ask",UUID=Q,WFAskActionPrompt="Befehl (ohne /app/)",WFInputType="Text",WFAskActionDefaultAnswer="getparamitems?param=all"),
 get([CAM+"/app/",out(Q,"Provided Input")],R2),
 act("showresult",Text=txt([out(R2,"Contents of URL")]))],255,59511)

S={
 "Auflösung":("rec_resolution",["4K","2.5K","FHD"]),
 "Clip-Länge":("rec_split_duration",["1min","3min","5min"]),
 "Mikrofon":("mic",["aus","an"]),
 "Zeitstempel im Video":("osd",["aus","an"]),
 "Frontbild drehen":("front_rotate",["auto","aus"]),
 "G-Sensor":("gsr_sensitivity",["aus","sehr niedrig","niedriger","niedrig","mittel","hoch"]),
 "Lautstärke":("speaker",["aus","sehr leise","leiser","leise","mittel","laut"]),
 "Stundenformat (hour_type)":("hour_type",["aus","an"]),
 "Datumsformat":("time_format",["yyyy-MM-dd","MM-dd-yyyy","dd-MM-yyyy"]),
 "Netzfrequenz":("light_fre",["50 Hz (Europa)","60 Hz"]),
 "Sprache":("language",["English","日本語","한국어","Français","Deutsch","Italiano","Español","简体中文","繁体中文"]),
 "Display-Standby":("screen_standby",["aus","30 s","1 min","3 min"]),
 "5-GHz-WLAN (Verbindung bricht ab)":("five_g_wifi",["aus","an"]),
}
data={k:{"param":p,"werte":{v:i for i,v in enumerate(vals)}} for k,(p,vals) in S.items()}
T,D,K,C,Sx,P,W,WK,V,I,E,R,X,RS,MT,MD,MS=[U() for _ in range(17)]
def k2(src,name,keytext,u): return act("getvalueforkey",UUID=u,WFInput=att(out(src,name)),WFDictionaryKey=keytext,WFGetDictionaryValueType="Value")
a=[comment(NOTE+" Ändert eine Einstellung der Kamera. Werte stammen aus getparamitems der D100; gesendet wird der Index des Werts. Danach mit 'Dashcam Befehl' und getparamvalue?param=all prüfen."),
 act("gettext",UUID=T,WFTextActionText=json.dumps(data,ensure_ascii=False)),
 act("detect.dictionary",UUID=D,WFInput=att(out(T,"Text"))),
 act("getvalueforkey",UUID=K,WFInput=att(out(D,"Dictionary")),WFGetDictionaryValueType="All Keys"),
 act("choosefromlist",UUID=C,WFInput=att(out(K,"Dictionary Value")),WFChooseFromListActionPrompt="Welche Einstellung?"),
 k2(D,"Dictionary",txt([out(C,"Chosen Item")]),Sx),
 k2(Sx,"Dictionary Value","param",P),
 k2(Sx,"Dictionary Value","werte",W),
 act("getvalueforkey",UUID=WK,WFInput=att(out(W,"Dictionary Value")),WFGetDictionaryValueType="All Keys"),
 act("choosefromlist",UUID=V,WFInput=att(out(WK,"Dictionary Value")),WFChooseFromListActionPrompt="Neuer Wert?"),
 k2(W,"Dictionary Value",txt([out(V,"Chosen Item")]),I),
 get([CAM+"/app/setting?param=enter"],E),
 get([CAM+"/app/setparamvalue?param=",out(P,"Dictionary Value"),"&value=",out(I,"Dictionary Value")],R),
 get([CAM+"/app/setting?param=exit"],X),
 k2(R,"Contents of URL","result",RS),
 act("gettext",UUID=MT,WFTextActionText=json.dumps({"0":"✓ übernommen","-1":"✗ von der Kamera abgelehnt"},ensure_ascii=False)),
 act("detect.dictionary",UUID=MD,WFInput=att(out(MT,"Text"))),
 k2(MD,"Dictionary",txt([out(RS,"Dictionary Value")]),MS),
 act("showresult",Text=txt([out(C,"Chosen Item"),": ",out(V,"Chosen Item"),"\n",out(MS,"Dictionary Value")]))]
sh["Dashcam Einstellungen"]=wf(a,4292093695,59446)
DT2,R3,RS3,MT3,MD3,MS3=[U() for _ in range(6)]
u=[comment(NOTE+" Setzt Datum und Uhrzeit der Kamera auf die des iPhones."),
 act("format.date",UUID=DT2,WFDate=txt([{"Type":"CurrentDate"}]),WFDateFormatStyle="Custom",WFDateFormat="yyyyMMddHHmmss"),
 get([CAM+"/app/setsystime?date=",out(DT2,"Formatted Date")],R3),
 k2(R3,"Contents of URL","result",RS3),
 act("gettext",UUID=MT3,WFTextActionText=json.dumps({"0":"✓ Uhrzeit übernommen","-1":"✗ von der Kamera abgelehnt"},ensure_ascii=False)),
 act("detect.dictionary",UUID=MD3,WFInput=att(out(MT3,"Text"))),
 k2(MD3,"Dictionary",txt([out(RS3,"Dictionary Value")]),MS3),
 act("showresult",Text=txt([out(MS3,"Dictionary Value")]))]
sh["Dashcam Uhrzeit setzen"]=wf(u,4271458815,59446)


os.makedirs(OUT,exist_ok=True)
for n,w in sh.items():
    with open(os.path.join(OUT,n+".shortcut"),"wb") as fh: plistlib.dump(w,fh,fmt=plistlib.FMT_BINARY)
print("\n".join(sh))
