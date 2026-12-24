# chapters.txt and youtube.md from the timeline
import film
C=[('K12','ಕೊರಗ ತನಿಯ ಯಾರು?'),('K13','ಕೊರಗರ ಬಗ್ಗೆ ಎರಡು ಮಾತು'),('K19','ಒಬ್ಬನೇ ಆದ ಮಗು'),('K25','ಬೈರಕ್ಕೆ ಮತ್ತು ಒಂದು ತುಂಡು ಬಟ್ಟೆ'),('K40','ಸಾವಿರ ಬುಟ್ಟಿಯ ಹರಕೆ'),('K43','ಏಳು ಜನರ ಹೊರೆ'),('K52','"ಹತ್ತಿರ ಬರಬೇಡ"'),('K56','ಮಾಪಲದ ಮರ'),('K66','ಕುತ್ತಾರಿನ ಹೋರಾಟ'),('K70','ಏಳು ಆದಿಸ್ಥಳ'),('K77','ನಾವು ಕೇಳಿಕೊಳ್ಳಬೇಕಾದ ಪ್ರಶ್ನೆ')]
o=['0:00 ಕಳೆದುಹೋದ ವಸ್ತು, ನೆನಪಾಗುವ ಅಜ್ಜ']; last=0
for k,n in C:
    t=int(next(a for q,a,_,b in film.T if q==k)); assert t-last>=10,(k,t); last=t; o.append(f'{t//60}:{t%60:02} {n}')
ch='\n'.join(o); open(film.B+'/chapters.txt','w').write(ch+'\n')
open(film.B+'/youtube.md','w').write(f"""# YouTube upload

Status: text ready 24 Dec 2026. Not uploaded. Turn on the altered/synthetic content label.
Files: final.mp4, thumbnail.jpg, subtitles_kn.srt

## Title
ಬಾಗಿಲಲ್ಲಿ ನಿಲ್ಲಿಸಿದ ಹುಡುಗ ದೈವ ಆದ ಕಥೆ | ಕೊರಗಜ್ಜ

## Description
ಏನಾದರೂ ಕಳೆದುಹೋದ್ರೆ ತುಳುನಾಡು ನೆನಪು ಮಾಡುವ ಅಜ್ಜ. ಒಂದು ಕಾಲದಲ್ಲಿ ಅವನು ಬಾಗಿಲಲ್ಲೇ ನಿಲ್ಲಿಸಿದ್ದ ಒಬ್ಬ ಸಣ್ಣ ಹುಡುಗ. ಕೊರಗ ತನಿಯನ ಬಾಲ್ಯ, ಬೈರಕ್ಕೆಯ ಪ್ರೀತಿ, ಮತ್ತೆ ಇವತ್ತೂ ನಮ್ಮ ಮುಂದೆ ಇರುವ ಒಂದು ಪ್ರಶ್ನೆ.

ಪಾಡ್ದನ ಊರಿಂದ ಊರಿಗೆ ಬದಲಾಗ್ತದೆ. ನಿಮ್ಮ ಊರಿನ ರೂಪ ಬೇರೆ ಇದ್ರೆ, ಅದೂ ಸರಿಯೇ.

ನಿಮಗೆ ಅಜ್ಜ ಎಂತ ಹುಡುಕಿಕೊಟ್ಟಿದ್ದಾನೆ? ಕಾಮೆಂಟಿನಲ್ಲಿ ಬರೆಯಿರಿ.

{ch}

Voice: AI audio. Visuals: AI illustrations. The daiva, the kola and the adisthalas are not shown.
Sources: Says Ol Melu (Koragajja), Swamy Koragajja Adisthala Kuthar website. Devotee and shrine accounts; the 800 years is shrine tradition.

#Koragajja #Tulunadu #OoruKathe
""")
