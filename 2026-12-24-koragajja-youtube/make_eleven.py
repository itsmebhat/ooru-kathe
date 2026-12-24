import re
t="\n".join(open(f"koragajja_part{i}.txt",encoding="utf-8").read().strip() for i in (1,2,3,4))
for a,b in [("ನಿಲ್ಲಿಸಲ್ಪಟ್ಟ","ನಿಲ್ಲಿಸಿದ್ದ"),("ನಡೆಯುತ್ತದೆ","ನಡೀತದೆ"),
 ("ಅವನ ಹೆಸರು ಕೊರಗ ತನಿಯ.","ಅವನ ಹೆಸರು... ಕೊರಗ ತನಿಯ."),
 ("ತೆಂಗಿನಕಾಯಿಯ ಬದಲು","ತೆಂಗಿನಕಾಯಿಯ ಬದಲು"),
 ("ಕಣ್ಣಲ್ಲಿ ನೀರು.","ಕಣ್ಣಲ್ಲಿ... ನೀರು."),
 ("ಕೊನೆಗೆ ಒಂದು ಕಾಲು ದೈವಸ್ಥಾನದ ಕಲಶದ ಮೇಲೆ ಇಟ್ಟ.","ಕೊನೆಗೆ ಒಂದು ಕಾಲು... ದೈವಸ್ಥಾನದ ಕಲಶದ ಮೇಲೆ ಇಟ್ಟ."),
 ("ಮರ ಉಂಟು. ಹಣ್ಣು ಉಂಟು. ಹುಡುಗ ಇಲ್ಲ.","ಮರ ಉಂಟು. ಹಣ್ಣು ಉಂಟು... ಹುಡುಗ ಇಲ್ಲ.")]:
    t=t.replace(a,b)
tags={"ಮನೆಯಲ್ಲಿ ಬೈಕಿನ":"[curious]","ಆ ಅಜ್ಜ ಯಾರು":"[pause] [curious]","ಅವನ ಹೆಸರು...":"[pause] [warm]",
"ಮೊದಲು ಕೊರಗರ":"[pause] [calm]","ಅಂಥ ಕಾಲದಲ್ಲಿ":"[serious]","ಮಗುವಿಗೆ ಬರೀ":"[soft, sad]","ಆಗ ಆ ದಾರಿಯಲ್ಲಿ":"[curious]",
"ದಾರಿಯಲ್ಲಿ ಬಂದವಳು":"[pause] [warm]","ಯಾಕೆ ಅಂದ್ರೆ ಅಷ್ಟು":"[soft]","ಒಮ್ಮೆ ಯೋಚನೆ ಮಾಡಿ.":"[pause] [thoughtful]",
"ಸಾವಿರ ಬುಟ್ಟಿ!":"[amused]","ಆದ್ರೆ ಒಂದು ವರ್ಷ":"[pause] [serious]","ಮೂವತ್ತು ಬಂಗುಡೆ!":"[amused]","ಅಂಗಳದ ತುದಿಗೆ":"[pause] [soft]",
"\"ಅಲ್ಲೇ ಇಡು.":"[stern]","ತನಿಯ ಕೇಳಿದ. \"ನಾನು":"[hurt, quiet]","ಈ ಪ್ರಶ್ನೆ ಒಮ್ಮೆ":"[pause] [serious]","ಅಷ್ಟೇ.":"[long pause] [whispers]",
"ಅವನು ಸತ್ತ ಅಂತ":"[pause] [calm]","ಮಾಯ ಆದ ಮೇಲೆ":"[pause] [curious]","ಒಮ್ಮೆ ಲೆಕ್ಕ ಹಾಕಿ.":"[pause] [warm]",
"ಈಗ ನಮಗೆ ನಾವೇ":"[long pause] [serious]","ಮುಂದಿನ ಸಲ":"[pause] [warm]","ನಿಮಗೆ ಅಜ್ಜ":"[cheerful]","ತುಳುನಾಡಿನ ಇನ್ನಷ್ಟು":"[warm]"}
out=[]; used=set()
for l in t.split("\n"):
    for k,v in tags.items():
        if l.startswith(k) and k not in used: l=f"{v} {l}"; used.add(k); break
    out.append(l)
print("unused tags:",[k for k in tags if k not in used])
parts=[[]]; total=sum(len(l)+1 for l in out); target=total/5; n=0
for l in out:
    if n>target-150 and len(parts)<5: parts.append([]); n=0
    parts[-1].append(l); n+=len(l)+1
md=["# Koragajja: ElevenLabs text","","Settings: your cloned voice (oqV6eNDSogtMnBO5J7DC), Eleven v3, stability 0.3, seed 29. One part per generation.",""]
for i,p in enumerate(parts,1):
    s="\n".join(p); open(f"eleven_part{i}.txt","w",encoding="utf-8").write(s)
    print(i,len(s)); md+=[f"## Part {i} (save as part{i}.mp3)","","```",s,"```",""]
open("eleven_text.md","w",encoding="utf-8").write("\n".join(md))
