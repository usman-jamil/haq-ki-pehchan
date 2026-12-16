# 4. کیا AI ان حدود سے نکل سکتی ہے؟

Status: draft

## ابھی کام جاری ہے، یا رک گیا ہے؟

ہر کسی نے فون پر کام جاری ہونے کا گول نشان گھومتے دیکھا ہے، اور سوچا ہے: کیا ابھی کام ہو رہا ہے، یا یہ کبھی مکمل نہیں ہوگا؟ [۱]

کمپیوٹر ایک **پروگرام (program)** چلاتا ہے: بالکل واضح ہدایات کی ایک فہرست، جن پر ایک ایک قدم کر کے عمل ہوتا ہے۔ کچھ پروگرام مکمل ہوتے ہیں اور جواب دیتے ہیں۔ کچھ ہمیشہ ایک چکر (loop) میں گھومتے رہتے ہیں۔ یہ تین چھوٹے پروگرام ہیں۔ [۲]

- **پروگرام A۔** ”10 سے شروع کریں۔ 0 تک پہنچنے تک 1 کم کرتے رہیں، پھر رک جائیں۔“ یہ دس اقدامات کے بعد رک جاتا ہے۔ آسان۔
- **پروگرام B۔** ”1 سے شروع کریں۔ کسی جفت عدد (even number) تک پہنچنے تک 2 جمع کرتے رہیں، پھر رک جائیں۔“ یہ کبھی نہیں رکتا: 1، 3، 5، 7، وغیرہ۔ طاق عدد (odd number) میں 2 جمع کرنے سے ہمیشہ ایک اور طاق عدد ملتا ہے۔ یہ بھی آسان ہے، جب بات سمجھ آ جائے۔
- **پروگرام C۔** ”ایک عدد سے شروع کریں۔ اگر وہ جفت ہے تو اسے آدھا کریں۔ اگر طاق ہے تو اسے 3 سے ضرب دیں اور 1 جمع کریں۔ جب 1 تک پہنچیں تو رک جائیں۔“ [۳]

پروگرام C کو 6 کے ساتھ آزمائیں: 6، 3، 10، 5، 16، 8، 4، 2، 1۔ یہ آٹھ اقدامات کے بعد رک جاتا ہے۔ 27 سے شروع کریں تو یہ 111 اقدامات تک گھومتا پھرتا ہے، 9,232 تک پہنچتا ہے، پھر 1 پر آ جاتا ہے۔ [۴]

کیا پروگرام C *ہر* ابتدائی عدد کے لیے رک جاتا ہے؟ کوئی نہیں جانتا۔ کمپیوٹروں نے دو ہزار ارب ارب سے زیادہ تک ہر ابتدائی عدد آزمایا ہے، اور ہر ایک 1 تک پہنچا۔ پھر بھی کسی نے ثابت نہیں کیا کہ ہر عدد پہنچے گا، اور کسی نے ایسا عدد تلاش نہیں کیا جو نہ پہنچے۔ [۵]

یوں کچھ پروگراموں کو سمجھنا آسان ہے، اور کچھ کو نہیں۔ اور انتظار کرنے سے فیصلہ نہیں ہوتا: ایک گھنٹے کے بعد بھی چلتا ہوا پروگرام اگلے منٹ مکمل ہو سکتا ہے، یا کبھی نہیں۔

> **پہیلی۔** کیا کوئی ایسا بے خطا جانچنے والا پروگرام (perfect checker) لکھ سکتا ہے جو کسی بھی دوسرے پروگرام کو پڑھے، اور محدود وقت میں درست بتائے کہ وہ پروگرام کبھی مکمل ہوگا یا نہیں؟
>
> اشارہ: کیا ہو اگر کوئی پروگرام جانچنے والے سے اپنے بارے میں پوچھے، اور پھر اس کے الٹ کرے؟ [۶]

## ٹیورنگ کا جواب

1936 میں، کسی بھی جدید کمپیوٹر کے بننے سے پہلے، ماہرِ ریاضی ایلن ٹیورنگ (Alan Turing) نے ایک ایسا سوال کیا جس کا مطلب یہی تھا۔ پہلے انہوں نے بہت سادہ انداز میں بتایا کہ کوئی بھی مرحلہ وار طریقۂ کار کیا کر سکتا ہے۔ تب سے ہر کمپیوٹر، اور اس پر چلنے والی ہر AI، ان کی بیان کردہ حدود کے اندر کام کرتی ہے۔ پھر انہوں نے دکھایا کہ کوئی بے خطا جانچنے والا پروگرام موجود نہیں ہو سکتا۔ [۷] [۸]

ان کا استدلال، جس صورت میں آج عام طور پر بتایا جاتا ہے، وہی الٹ پھیر استعمال کرتا ہے جو آپ نے دوسرے باب میں دیکھی۔ فرض کریں کسی کے پاس بے خطا جانچنے والا پروگرام ہے۔ پروگرام متن کی صورت میں لکھے جاتے ہیں، اس لیے ایک پروگرام کو دوسرا پڑھنے کے لیے دیا جا سکتا ہے، یہاں تک کہ خود اس کا اپنا متن بھی۔ جانچنے والے کی مدد سے ایک مخالف پروگرام بنائیں۔ اسے *اُلٹا* کہیں۔ اُلٹا ایک پروگرام پڑھتا ہے، جانچنے والے سے پوچھتا ہے کہ اگر اس پروگرام کو اپنا ہی متن دیا جائے تو کیا یہ مکمل ہوگا، اور پھر الٹ کرتا ہے: [۹]

- اگر جانچنے والا کہے ”یہ مکمل ہوتا ہے“، تو اُلٹا ہمیشہ ایک چکر میں گھومتا رہتا ہے۔
- اگر جانچنے والا کہے ”یہ کبھی مکمل نہیں ہوتا“، تو اُلٹا فوراً رک جاتا ہے۔ [۱۰]

اب اُلٹا کو اس کا اپنا متن دیں، اور دونوں صورتوں پر آہستہ آہستہ غور کریں۔

| جانچنے والا اُلٹا کے بارے میں کہتا ہے کہ۔۔۔ | تو اُلٹا اس کے الٹ کرتا ہے۔۔۔ | کیا جانچنے والا درست تھا؟ |
| --- | --- | --- |
| مکمل ہوتا ہے | ہمیشہ چکر میں گھومتا رہتا ہے | نہیں |
| کبھی مکمل نہیں ہوتا | فوراً رک جاتا ہے | نہیں |

[۱۱]

جانچنے والا اُلٹا کے بارے میں جو بھی کہتا ہے، غلط ہے۔ مگر ہم نے فرض کیا تھا کہ جانچنے والا کبھی غلط نہیں ہوتا۔ یہ پھر دوسرے باب کا نائی ہے: ایسی خصوصیات جن میں تضاد ہے، اس لیے کوئی چیز ان پر پوری نہیں اتر سکتی۔ اُلٹا جانچنے والے سے چند سادہ اقدامات میں بنتا ہے، لہٰذا اگر جانچنے والا موجود ہوتا تو اُلٹا بھی ہوتا۔ اُلٹا موجود نہیں ہو سکتا، لہٰذا بے خطا جانچنے والا بھی موجود نہیں ہو سکتا۔ [۱۲]

اُلٹا اس طرح بنایا گیا ہے کہ اپنے ہی بارے میں جانچنے والے سے اختلاف کرے، جیسے گوڈل (Gödel) کا بیان اپنے ہی ثبوت کے بارے میں بات کرتا تھا۔

اس کا مطلب یہ نہیں کہ ہم کبھی نہیں بتا سکتے کہ کوئی پروگرام مکمل ہوگا یا نہیں۔ پروگرام A اور B کے لیے ہم بتا سکتے ہیں، اور پروگرامر روز ایسے سوال حل کرتے ہیں۔ پروگرام C کا فیصلہ بھی شاید کسی دن ایک ذہین ثبوت سے ہو جائے۔ ٹیورنگ نے یہ ثابت کیا کہ کوئی ایک طریقہ ان سب کا فیصلہ نہیں کر سکتا۔ [۱۳]

## دو قسم کی حدود

پہلے باب میں ایک مختلف قسم کی حد سامنے آئی۔ راستوں کی فہرست لمبی ہے، مگر محدود ہے۔ بیس شہروں کے لیے ایک کمپیوٹر جو فی سیکنڈ ایک ارب راستے جانچتا ہے، اسے تقریباً دو سال درکار ہیں؛ ہزار گنا تیز کمپیوٹر کو ایک دن سے کم وقت لگے گا۔ کوئی زیادہ ذہین طریقہ شاید ایک دن اس فہرست کو مختصر کر دے۔ یہ حد وقت کے بارے میں ہے۔ [۱۴]

ٹیورنگ کی حد وقت کی نہیں ہے۔ جانچنے والے کو تیز مشین دیں، زیادہ میموری (memory) دیں، ہزار سال دیں: اُلٹا پھر بھی اسے شکست دے گا۔ ایسا کوئی طریقہ ہی نہیں جس کا انتظار کیا جائے۔

## اور AI؟

AI ایک ذریعہ ہے جسے لوگ اپنے مقاصد پورے کرنے کے لیے بناتے ہیں۔ اس کی تربیت چاہے جس طرح ہوئی ہو، AI کمپیوٹر پر ایک پروگرام کی صورت میں چلتی ہے۔ اس کی ہدایات کی فہرست بہت طویل ہو سکتی ہے، اور یہ ہدایات ڈیٹا سے سیکھنے کے عمل کے ذریعے تشکیل پا سکتی ہیں، اور ان میں اتفاق (chance) بھی شامل ہو سکتا ہے، جیسے سکہ اچھالنا۔ پھر بھی یہ اسی قسم کا مرحلہ وار طریقۂ کار ہے جسے ٹیورنگ نے بیان کیا۔ اتفاق بھی اسے اس دائرے سے باہر نہیں لے جاتا: جو بات سکہ اچھالنے والا پروگرام قابلِ اعتماد طور پر طے کر سکتا ہے، وہ سکہ استعمال نہ کرنے والا پروگرام بھی طے کر سکتا ہے، اگرچہ شاید کہیں زیادہ آہستگی سے۔ [۱۵]

یوں دونوں قسم کی حدود اس پر لاگو ہوتی ہیں۔ رفتار پہلی قسم کی حد میں مدد دیتی ہے۔ دوسری قسم میں کوئی چیز مدد نہیں دیتی۔ AI بہت سے پروگراموں کے بارے میں درست ہو سکتی ہے، ان سے کہیں زیادہ پروگراموں کے بارے میں جنہیں کوئی شخص جانچ سکتا ہے، مگر یہ بے خطا جانچنے والا پروگرام نہیں بن سکتی۔ نہ یہ، یا کوئی بھی پروگرام، حساب کے تمام درست بیانات پیش کر سکتا ہے اور ان میں ایک بھی غلط بیان نہ ہو۔ [۱۶]

کیا انسانی ذہن ان حدود سے نکل سکتے ہیں؟ یہ الگ سوال ہے، اور کتابچہ اسے حل طلب چھوڑتا ہے۔ یہاں دعویٰ صرف مشینوں کے بارے میں ہے: زیادہ تیز مشین بھی مشین ہی ہے۔ [۱۷]

یہ سب AI کی اہمیت کم نہیں کرتا۔ یہ کسی بھی انسان سے زیادہ تیزی سے تلاش کرتی ہے، ایسے نمونے پہچانتی ہے جن پر پہلے کسی کی نظر نہیں پڑی تھی، اور ایسے مسائل حل کرنے میں ماہرینِ ریاضی کی مدد کر چکی ہے جو کئی دہائیوں سے حل طلب تھے۔ [۱۸]

## ایک طریقہ اور اس کی پہنچ

تین دائروں کی تصویر (شکل 2.1) میں AI تلاش کی جا سکنے والی چیزوں میں سے زیادہ چیزیں تلاش کرتی ہے، اور زیادہ تیزی سے؛ قواعد جو کچھ ثابت کر سکتے ہیں، وہ انہی قواعد سے متعین رہتا ہے۔

غور کریں کہ گزشتہ تین ابواب نے کیا دکھایا ہے۔ ثبوت ایک طریقہ ہے، اور اس کی ایک حد ہے۔ حسابی عمل (computation) ایک طریقہ ہے، اور اس کی ایک حد ہے۔ دونوں صورتوں میں سچائی اس مقام سے آگے تک موجود تھی جہاں طریقے کی پہنچ ختم ہوئی۔ اب تک ہر مثال ریاضی کے اندر تھی۔ ریاضی سے باہر، کیا کسی طریقے کی پہنچ ہی سچائی کی پہنچ ہے؟

*جوابات کتابچے کے آخر میں ہیں۔*

## جوابات (جوابات کے صفحے کے لیے)

- پہیلی۔ نہیں۔ ایلن ٹیورنگ نے 1936 میں یہ دکھایا۔ اگر بے خطا جانچنے والا پروگرام موجود ہوتا تو ہم اُلٹا بنا سکتے، ایک ایسا پروگرام جو جانچنے والے سے اپنے بارے میں پوچھتا اور الٹ کرتا۔ جانچنے والا اُلٹا کے بارے میں جو بھی کہتا، غلط ہوتا۔ لہٰذا کوئی پروگرام ہر پروگرام کے بارے میں نہیں بتا سکتا کہ وہ مکمل ہوگا یا نہیں۔ مخصوص پروگراموں کا فیصلہ اکثر کیا جا سکتا ہے؛ جو موجود نہیں ہو سکتا وہ ایک ایسا طریقہ ہے جو ان سب کا فیصلہ کرے، چاہے مشین کتنی ہی تیز ہو۔ [۱۹] [۲۰] [۲۱]

---

## Translator’s notes (editorial — not for print)

| # | Place (heading, paragraph) | Type | English | Urdu used | Doubt or options |
| --- | --- | --- | --- | --- | --- |
| 1 | Still working, or stuck?, block 4 | TERM | never finish | مکمل ہونا / رک جانا | Completion and stopping used as in source program behavior. |
| 2 | Still working, or stuck?, block 5 | TERM | loop for ever | ہمیشہ چکر میں گھومنا | Master glossary term loop. |
| 3 | Still working, or stuck?, block 6 | PUZZLE | Start with a number | ایک عدد سے شروع کریں | Source should specify positive whole numbers for Collatz; 0 loops. Kept as source, no silent correction. |
| 4 | Still working, or stuck?, block 7 | PUZZLE | Start at 27 | 111 اقدامات؛ 9,232 | 6 takes eight steps; 27 takes 111 steps and reaches 9,232. Calculations checked. |
| 5 | Still working, or stuck?, block 8 | PUZZLE | two thousand | دو ہزار ارب ارب | 2,000 × 10^18 = 2 × 10^21; source bound retained and needs independent verification. |
| 6 | Still working, or stuck?, block 10 | TERM | perfect checker; will ever finish | بے خطا جانچنے والا پروگرام؛ مکمل ہونا / رک جانا | Master glossary rendering; distinguishes correctness from general perfection. Completion and stopping used as in source program behavior. |
| 7 | Turing's answer, block 12 | NAME | Alan Turing | ایلن ٹیورنگ (Alan Turing) | Confirm transliteration and historical date. |
| 8 | Turing's answer, block 12 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary rendering; distinguishes correctness from general perfection. |
| 9 | Turing's answer, block 13 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary rendering; distinguishes correctness from general perfection. |
| 10 | Turing's answer, block 14 | TERM | it finishes; loop for ever | مکمل ہونا / رک جانا؛ ہمیشہ چکر میں گھومنا | Completion and stopping used as in source program behavior. Master glossary term loop. |
| 11 | Turing's answer, block 16 | TERM | loops for ever | ہمیشہ چکر میں گھومنا | Master glossary term loop. |
| 12 | Turing's answer, block 17 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary rendering; distinguishes correctness from general perfection. |
| 13 | Turing's answer, block 19 | TERM | program will finish | مکمل ہونا / رک جانا | Completion and stopping used as in source program behavior. |
| 14 | Two kinds of limit, block 21 | TERM | routes | راستہ / راستے | Provisional term retained; mathematical route, not road distance. |
| 15 | And AI?, block 24 | MEANING | anything a coin-tossing program | سکہ اچھالنے والا پروگرام؛ قابلِ اعتماد | Randomized vs deterministic computation claim requires mathematical conditions; preserved faithfully. |
| 16 | And AI?, block 25 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary rendering; distinguishes correctness from general perfection. |
| 17 | And AI?, block 26 | STANDING | Do human minds escape | یہ الگ سوال ہے | Human cognition remains open; no claim that human minds do or do not exceed machines. |
| 18 | And AI?, block 27 | MEANING | searches faster than any person | کسی بھی انسان سے زیادہ تیزی سے | Broad AI comparison retained as source; qualify and substantiate before final publication. |
| 19 | Answers (for the answers page), block 33 | NAME | Alan Turing | ایلن ٹیورنگ (Alan Turing) | Confirm transliteration and historical date. |
| 20 | Answers (for the answers page), block 33 | PUZZLE | a perfect checker existed | بے خطا جانچنے والا پروگرام؛ اُلٹا | Both branches of the self-input contradiction preserved. |
| 21 | Answers (for the answers page), block 33 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary rendering; distinguishes correctness from general perfection. |

## Self-check (draft)

1. Yes — 33 source content blocks mapped in order, including 7 headings and 0 unchanged figure briefs. Editorial HTML comments and Claims to verify omitted intentionally. Label tables and notes are non-print editorial additions.
2. Draft check — hedges and standing retained; review STANDING/MEANING rows 15, 17, 18 before final approval.
3. Draft check — approved distinctions retained: پہچان for recognition, جانچنا for checking, تصدیق for verification, ثبوت for proof, استدلال for reasoning, شواہد for evidence. Source face/pattern recognition examples use ordinary Urdu where applicable.
4. Yes, as applicable — current three expressions retained in their source contexts; obsolete beyond measurement not introduced.
5. Yes — 0 Quran reference occurrences, including ranges, match source exactly. No independent ayah translation or Arabic quotation added. QURAN rows none need scholarly review.
6. Draft check — source numerical values preserved. See PUZZLE rows 3, 4, 5, 20. Arithmetic, where applicable, checked separately; contemporary research bounds and historical claims are not independently fact-checked.
7. Yes — AI retained; مصنوعی ذہانت not used in printable text.
8. Yes — no comparison of civilisations, anti-science argument, or removed social argument added.
9. Draft check — master glossary takes precedence over older repository variants. Provisional/new choices are in TERM rows 1, 2, 6, 8, 9, 10, 11, 12, 13, 14, 16, 21; final independent terminology review pending.
10. Draft check — English glosses accompany complex terms on introduction where practical. Fluency and meaning reviewed; final professional bilingual proofreading still required.
