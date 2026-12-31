# Miniature Motion — خط إنتاج مثبت على AVX-512 (GitHub Actions)
الطريقة المحورية بترتيبها، لا النص حرفياً:
1. اختيار الموضوع والبحث الموثق (research/story.csv -> facts/places/series + gaps)
2. كتابة النص (جملة في كل سطر، 14-15 دقيقة)
3. الصوت ثم التفريغ/المحاذاة: align.py يعطي زمن كل كلمة + SRT (words.json)
4. رسم المشاهد المسطحة (plate/shade + خرائط GIS + مكتب صحفي) بأزمنة الصوت
5. تحريك إطاراً بإطار 30fps (render.py) — لا زوم على صور ثابتة
6. الرندر والتجميع: finish.py + qc.py + thumb.py
7. فحص الجودة والتسليم (فيديو + مصغرة + SRT + وصف)

التشغيل: Actions -> Miniature Motion Film AVX-512 -> Run workflow
- mode=smoke: تجربة سريعة (لقطة 0 فقط) للتحقق من AVX-512 والمحرك
- mode=film: الفيلم الكامل (يحتاج in/voice.* + in/text.txt + episode.py الخاص بالقصة)
كل تشغيل يطبع اسم المعالج و AVX512F: YES/NO أولاً. إن ظهر NO أعد التشغيل لآلة أخرى.
