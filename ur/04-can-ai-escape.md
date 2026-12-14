# 4. کیا AI ان حدود سے نکل سکتی ہے؟

Status: draft

## ابھی کام جاری ہے، یا رک گیا ہے؟

ہر کسی نے فون پر کام جاری ہونے کا گول نشان گھومتے دیکھا ہے، اور سوچا ہے: کیا ابھی کام ہو رہا ہے، یا یہ کبھی مکمل نہیں ہوگا؟ [1]

کمپیوٹر ایک **پروگرام (program)** چلاتا ہے: بالکل واضح ہدایات کی ایک فہرست، جن پر ایک ایک قدم کر کے عمل ہوتا ہے۔ کچھ پروگرام مکمل ہوتے ہیں اور جواب دیتے ہیں۔ کچھ ہمیشہ ایک چکر (loop) میں گھومتے رہتے ہیں۔ یہ تین چھوٹے پروگرام ہیں۔ [2] [3] [4]

- **پروگرام A۔** ”10 سے شروع کریں۔ 0 تک پہنچنے تک 1 کم کرتے رہیں، پھر رک جائیں۔“ یہ دس اقدامات کے بعد رک جاتا ہے۔ آسان۔
- **پروگرام B۔** ”1 سے شروع کریں۔ کسی جفت عدد (even number) تک پہنچنے تک 2 جمع کرتے رہیں، پھر رک جائیں۔“ یہ کبھی نہیں رکتا: 1، 3، 5، 7، وغیرہ۔ طاق عدد (odd number) میں 2 جمع کرنے سے ہمیشہ ایک اور طاق عدد ملتا ہے۔ یہ بھی آسان ہے، جب بات سمجھ آ جائے۔
- **پروگرام C۔** ”ایک عدد سے شروع کریں۔ اگر وہ جفت ہے تو اسے آدھا کریں۔ اگر طاق ہے تو اسے 3 سے ضرب دیں اور 1 جمع کریں۔ جب 1 تک پہنچیں تو رک جائیں۔“ [5]

پروگرام C کو 6 کے ساتھ آزمائیں: 6، 3، 10، 5، 16، 8، 4، 2، 1۔ یہ آٹھ اقدامات کے بعد رک جاتا ہے۔ 7 کے ساتھ آزمائیں: 7، 22، 11، 34، 17، 52، 26، 13، 40، 20، 10، 5، 16، 8، 4، 2، 1۔ یہ بھی رک جاتا ہے۔ 27 سے شروع کریں تو یہ 111 اقدامات تک بھٹکتا ہے، 9,232 تک پہنچتا ہے، اور پھر نیچے 1 تک آتا ہے۔ [6]

کیا پروگرام C *ہر* ابتدائی عدد کے لیے رک جاتا ہے؟ کوئی نہیں جانتا۔ کمپیوٹروں نے دو ہزار ارب ارب سے زیادہ تک ہر ابتدائی عدد آزمایا ہے، اور ہر ایک 1 تک پہنچا۔ پھر بھی کسی نے ثابت نہیں کیا کہ ہر عدد پہنچے گا، اور کسی نے ایسا عدد تلاش نہیں کیا جو نہ پہنچے۔ [7]

یوں کچھ پروگرام سمجھنا آسان ہے، اور کچھ نہیں۔ اور انتظار کرنے سے فیصلہ نہیں ہوتا: ایک گھنٹے کے بعد بھی چلتا ہوا پروگرام اگلے منٹ مکمل ہو سکتا ہے، یا کبھی نہیں۔ [8]

> **پہیلی۔** کیا کوئی ایسا بے خطا جانچنے والا پروگرام (perfect checker) لکھ سکتا ہے جو کسی بھی دوسرے پروگرام کو پڑھے، اور محدود وقت میں درست بتائے کہ وہ پروگرام کبھی مکمل ہوگا یا نہیں؟
>
> اشارہ: کیا ہو اگر کوئی پروگرام جانچنے والے سے اپنے بارے میں پوچھے، اور پھر اس کے الٹ کرے؟ [9] [10] [11]

## ٹیورنگ کا جواب

1936 میں، کسی بھی جدید کمپیوٹر کے بننے سے پہلے، ماہرِ ریاضی ایلن ٹیورنگ (Alan Turing) نے ایک ایسا سوال کیا جس کا مطلب یہی تھا۔ پہلے انہوں نے بہت سادہ انداز میں بتایا کہ کوئی بھی مرحلہ وار طریقۂ کار کیا کر سکتا ہے۔ تب سے ہر کمپیوٹر، اور اس پر چلنے والی ہر AI، ان کی بیان کردہ حدود کے اندر کام کرتی ہے۔ پھر انہوں نے دکھایا کہ کوئی بے خطا جانچنے والا پروگرام موجود نہیں ہو سکتا۔ [12] [13] [14]

ان کا استدلال، جس صورت میں آج عام طور پر بتایا جاتا ہے، وہی الٹ پھیر استعمال کرتا ہے جو آپ نے دوسرے باب میں دیکھی۔ فرض کریں کسی کے پاس بے خطا جانچنے والا پروگرام ہے۔ پروگرام متن کی صورت میں لکھے جاتے ہیں، اس لیے ایک پروگرام کو دوسرا پڑھنے کے لیے دیا جا سکتا ہے، یہاں تک کہ خود اس کا اپنا متن بھی۔ جانچنے والے کی مدد سے ایک مخالف پروگرام بنائیں۔ اسے *اُلٹا* کہیں۔ اُلٹا ایک پروگرام پڑھتا ہے، جانچنے والے سے پوچھتا ہے کہ اگر اس پروگرام کو اپنا ہی متن دیا جائے تو کیا یہ مکمل ہوگا، اور پھر الٹ کرتا ہے: [15] [16]

- اگر جانچنے والا کہے ”یہ مکمل ہوتا ہے“، تو اُلٹا ہمیشہ ایک چکر میں گھومتا رہتا ہے۔
- اگر جانچنے والا کہے ”یہ کبھی مکمل نہیں ہوتا“، تو اُلٹا فوراً رک جاتا ہے۔ [17]

اب اُلٹا کو اس کا اپنا متن دیں، اور دونوں صورتوں پر آہستہ آہستہ غور کریں۔

| جانچنے والا اُلٹا کے بارے میں کہتا ہے کہ۔۔۔ | تو اُلٹا اس کے الٹ کرتا ہے۔۔۔ | کیا جانچنے والا درست تھا؟ |
| --- | --- | --- |
| مکمل ہوتا ہے | ہمیشہ چکر میں گھومتا رہتا ہے | نہیں |
| کبھی مکمل نہیں ہوتا | فوراً رک جاتا ہے | نہیں |

[18]

جانچنے والا اُلٹا کے بارے میں جو بھی کہتا ہے، غلط ہے۔ مگر ہم نے فرض کیا تھا کہ جانچنے والا کبھی غلط نہیں ہوتا۔ یہ پھر دوسرے باب کا نائی ہے: ایسی خصوصیات جن میں تضاد ہے، اس لیے کوئی چیز ان پر پوری نہیں اتر سکتی۔ اُلٹا جانچنے والے سے چند سادہ اقدامات میں بنتا ہے، لہٰذا اگر جانچنے والا موجود ہوتا تو اُلٹا بھی ہوتا۔ اُلٹا موجود نہیں ہو سکتا، لہٰذا بے خطا جانچنے والا بھی موجود نہیں ہو سکتا۔ [19]

اُلٹا اس طرح بنایا گیا ہے کہ اپنے ہی بارے میں جانچنے والے سے اختلاف کرے، جیسے گوڈل (Gödel) کا بیان اپنے ہی ثبوت کے بارے میں بات کرتا تھا۔

اس کا مطلب یہ نہیں کہ ہم کبھی نہیں بتا سکتے کہ کوئی پروگرام مکمل ہوگا یا نہیں۔ پروگرام A اور B کے لیے ہم بتا سکتے ہیں، اور پروگرامر روز ایسے سوال حل کرتے ہیں۔ پروگرام C کا فیصلہ بھی شاید کسی دن ایک ذہین ثبوت سے ہو جائے۔ ٹیورنگ نے یہ ثابت کیا کہ کوئی ایک طریقہ ان سب کا فیصلہ نہیں کر سکتا۔ [20]

## دو قسم کی حدود

پہلے باب میں ایک مختلف قسم کی حد سامنے آئی۔ تیس شہروں کے تمام راستے آزمانے میں ایک تیز کمپیوٹر کو کائنات کی عمر سے کہیں زیادہ وقت لگے گا۔ مگر راستوں کی فہرست محدود ہے۔ زیادہ تیز مشین اس فہرست میں زیادہ آگے پہنچ جاتی ہے۔ بیس شہروں کے لیے ایک ارب راستے فی سیکنڈ جانچنے والے کمپیوٹر کو تقریباً دو سال درکار ہیں؛ اس سے ہزار گنا تیز کمپیوٹر کو ایک دن سے کم وقت درکار ہوگا۔ اور شاید کوئی زیادہ ذہین طریقہ ایک دن فہرست مختصر کر دے۔ یہ حد وقت کی ہے۔ [21]

ٹیورنگ کی حد وقت کی نہیں ہے۔ جانچنے والے کو تیز مشین دیں، زیادہ میموری (memory) دیں، ہزار سال دیں: اُلٹا پھر بھی اسے شکست دے گا۔ ایسا کوئی طریقہ ہی نہیں جس کا انتظار کیا جائے۔ [22] [23]

## اور AI؟

AI ایک ذریعہ ہے جسے لوگ اپنے مقاصد پورے کرنے کے لیے بناتے ہیں۔ اس کی تربیت چاہے جس طرح ہوئی ہو، AI کمپیوٹر پر ایک پروگرام کی صورت میں چلتی ہے۔ اس کی ہدایات بہت وسیع ہو سکتی ہیں، ڈیٹا (data) سے سیکھنے کے ذریعے تشکیل پائی ہو سکتی ہیں، اور ان میں اتفاق (chance) بھی شامل ہو سکتا ہے، جیسے سکہ اچھالنا۔ پھر بھی یہ اسی قسم کا مرحلہ وار طریقۂ کار ہے جسے ٹیورنگ نے بیان کیا تھا، اور سکہ اچھالنے والے پروگرام کی نقل ایسا پروگرام بھی کر سکتا ہے جو سکہ نہ اچھالے۔ [24] [25]

یوں دونوں قسم کی حدود اس پر لاگو ہوتی ہیں۔ رفتار پہلی قسم کی حد میں مدد دیتی ہے۔ دوسری قسم میں کوئی چیز مدد نہیں دیتی۔ AI بہت سے پروگراموں کے بارے میں درست ہو سکتی ہے، ان سے کہیں زیادہ جنہیں کوئی شخص جانچ سکتا ہے، مگر یہ بے خطا جانچنے والا پروگرام نہیں بن سکتی۔ نہ یہ، یا کوئی بھی پروگرام، حساب کے تمام درست بیانات پیش کر سکتا ہے اور ان میں ایک بھی غلط بیان نہ ہو۔ [26]

کیا انسانی ذہن ان حدود سے نکل سکتے ہیں؟ یہ الگ سوال ہے، اور کتابچہ اسے حل طلب چھوڑتا ہے۔ یہاں دعویٰ صرف مشینوں کے بارے میں ہے: زیادہ تیز مشین بھی مشین ہی ہے۔ [27]

## AI کیا کرتی ہے؟

یہ باتیں AI کی اہمیت کم نہیں کرتیں۔ یہ کسی بھی انسان سے تیزی سے تلاش کرتی ہے اور ایسے نمونے دیکھتی ہے جن پر کسی نے غور نہیں کیا تھا۔ یہ پہلے ہی ماہرینِ ریاضی کو ایسے مسائل حل کرنے میں مدد دے چکی ہے جو کئی دہائیوں سے حل طلب تھے۔ ہمارا علم تیزی سے بڑھ رہا ہے۔

## تین دائروں کی طرف واپسی

تین دائروں کی تصویر (شکل I.1) میں AI اس میں سے زیادہ تلاش کرتی ہے جسے تلاش کیا جا سکتا ہے، اور زیادہ تیزی سے۔ مگر قواعد کیا ثابت کر سکتے ہیں، یہ قواعد سے طے ہوتا ہے، تلاش کرنے والے کی رفتار سے نہیں۔ AI ہماری تلاش کا دائرہ بڑھا سکتی ہے؛ یہ سچائی اور ثبوت کے درمیان کا فرق ختم نہیں کر سکتی۔

اب تک ہر حد ریاضی کے اندر تھی، جہاں کم از کم کسی بیان کو ٹھیک ٹھیک لکھا جا سکتا ہے۔ زندگی میں اہمیت رکھنے والی زیادہ تر باتیں اس طرح لکھی ہی نہیں جا سکتیں۔ وہاں سچائی کا کیا ہوتا ہے؟

*جوابات کتابچے کے آخر میں ہیں۔*

## جوابات (جوابات کے صفحے کے لیے)

- پہیلی۔ نہیں۔ ایلن ٹیورنگ نے 1936 میں یہ دکھایا۔ اگر بے خطا جانچنے والا پروگرام موجود ہوتا تو ہم اُلٹا بنا سکتے، ایک ایسا پروگرام جو جانچنے والے سے اپنے بارے میں پوچھتا اور الٹ کرتا۔ جانچنے والا اُلٹا کے بارے میں جو بھی کہتا، غلط ہوتا۔ لہٰذا کوئی پروگرام ہر پروگرام کے بارے میں نہیں بتا سکتا کہ وہ مکمل ہوگا یا نہیں۔ مخصوص پروگراموں کا فیصلہ اکثر کیا جا سکتا ہے؛ جو موجود نہیں ہو سکتا وہ ایک ایسا طریقہ ہے جو ان سب کا فیصلہ کرے، چاہے مشین کتنی ہی تیز ہو۔ [28]

---

## Translator’s notes (editorial — not for print)

| # | Place (heading, paragraph) | Type | English | Urdu used | Doubt or options |
| --- | --- | --- | --- | --- | --- |
| 1 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 1 | TERM | finish (program) | مکمل ہونا | Older provisional term; retain for programs. |
| 2 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 2 | TERM | program; loop; finish | پروگرام؛ چکر؛ مکمل ہونا | Loop/finish are older provisional entries; English gloss at first specialised use. |
| 3 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 2 | TERM | finish (program); loop | مکمل ہونا؛ چکر | Older provisional term; retain for programs. Older provisional term; retain. |
| 4 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 2 | TERM | program; loop | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 5 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 3 | TERM | even number; odd number | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 6 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 4 | PUZZLE | Collatz sequences 6, 7, 27 | 6؛ 7؛ 27 | Verified 8, 16, 111 steps respectively; 27 reaches peak 9232. Source does not explicitly restrict starting numbers to positive integers; flag rather than fix. |
| 7 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 5 | MEANING | more than two thousand billion billion | دو ہزار ارب ارب سے زیادہ | Preserves magnitude (>2×10^21); current record not independently verified. |
| 8 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 6 | TERM | finish (program) | مکمل ہونا | Older provisional term; retain for programs. |
| 9 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 7 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary supersedes older کامل جانچنے والا; terminology provisional until proofreader accepts. |
| 10 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 7 | TERM | finish (program); perfect checker | مکمل ہونا؛ بے خطا جانچنے والا پروگرام | Older provisional term; retain for programs. Master glossary proposal supersedes older کامل جانچنے والا. |
| 11 | ابھی کام جاری ہے، یا رک گیا ہے؟, block 7 | TERM | perfect checker | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 12 | ٹیورنگ کا جواب, block 1 | NAME | Alan Turing | ایلن ٹیورنگ | Confirm spelling and historical context. |
| 13 | ٹیورنگ کا جواب, block 1 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary proposal supersedes older کامل جانچنے والا. |
| 14 | ٹیورنگ کا جواب, block 1 | TERM | Alan Turing | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 15 | ٹیورنگ کا جواب, block 2 | PUZZLE | Ulta reads a program, then does the opposite | اُلٹا | Both outcomes checked; program name preserved. |
| 16 | ٹیورنگ کا جواب, block 2 | TERM | finish (program); perfect checker | مکمل ہونا؛ بے خطا جانچنے والا پروگرام | Older provisional term; retain for programs. Master glossary proposal supersedes older کامل جانچنے والا. |
| 17 | ٹیورنگ کا جواب, block 3 | TERM | finish (program); loop | مکمل ہونا؛ چکر | Older provisional term; retain for programs. Older provisional term; retain. |
| 18 | ٹیورنگ کا جواب, block 5 | TERM | finish (program); loop | مکمل ہونا؛ چکر | Older provisional term; retain for programs. Older provisional term; retain. |
| 19 | ٹیورنگ کا جواب, block 6 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary proposal supersedes older کامل جانچنے والا. |
| 20 | ٹیورنگ کا جواب, block 8 | TERM | finish (program) | مکمل ہونا | Older provisional term; retain for programs. |
| 21 | دو قسم کی حدود, block 1 | TERM | route | راستہ | Original repository provisional route term; retained from master glossary. |
| 22 | دو قسم کی حدود, block 2 | STANDING | no method exists | ایسا کوئی طریقہ ہی نہیں | Mathematical impossibility, not a speed claim. |
| 23 | دو قسم کی حدود, block 2 | TERM | memory | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 24 | اور AI؟, block 1 | MEANING | a program that tosses coins can be imitated | سکہ اچھالنے والے پروگرام کی نقل | Meaning of deterministic simulation of random behaviour needs mathematical review; no additional claim introduced. |
| 25 | اور AI؟, block 1 | TERM | data; chance | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 26 | اور AI؟, block 2 | TERM | perfect checker | بے خطا جانچنے والا پروگرام | Master glossary proposal supersedes older کامل جانچنے والا. |
| 27 | اور AI؟, block 3 | STANDING | do human minds escape these limits? | کتابچہ اسے حل طلب چھوڑتا ہے | Human/machine neutrality retained. |
| 28 | جوابات (جوابات کے صفحے کے لیے), block 1 | TERM | finish (program); perfect checker | مکمل ہونا؛ بے خطا جانچنے والا پروگرام | Older provisional term; retain for programs. Master glossary proposal supersedes older کامل جانچنے والا. |

## Self-check (draft)

1. Yes — source heading count 8; draft 8. Body, lists and tables translated in source order; writer comments and Claims to verify intentionally excluded. Final paragraph-level bilingual proofread pending.
2. Draft review: standing and hedges preserved; see STANDING rows 22, 27 and MEANING/TONE rows 6, 7, 15, 24.
3. Draft review: glossary distinctions retained; natural face recognition kept where explicitly used by source. See TERM rows 1, 2, 3, 4, 5, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 20, 21, 23, 25, 26, 28.
4. Yes, as applicable; source wording and contextual distinctions retained.
5. Yes — Quran reference sequences compared including ranges (0 references). No Arabic ayah quotation or independent verse translation added; QURAN rows none require scholar review.
6. Draft check: Sequences and Ulta cases checked. External numerical claims and dates not independently verified. See relevant notes.
7. Yes — AI retained, prohibited translated form not used in manuscript.
8. Yes — no new civilisational comparison or anti-science argument introduced.
9. Draft review — approved master glossary takes precedence. Provisional terms and recorded choices are listed (TERM rows 1, 2, 3, 4, 5, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 20, 21, 23, 25, 26, 28); exhaustive independent glossary audit pending.
10. Draft review — complex terms glossed in English at their first specialised occurrence where practical; precise Urdu prioritised. Final bilingual proofreading required, not a print-ready sign-off.
