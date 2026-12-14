# 2. ایک حیران کن انکشاف

Status: draft

## تین الفاظ: بنیادی اصول، قاعدہ، ثبوت

کہانی سے پہلے تین الفاظ، ہر ایک کے ساتھ ایک مثال۔

یہ ایک بہت چھوٹا سا کھیل ہے، جو پنسل اور کاغذ سے کھیلا جاتا ہے۔ [1]

- **بنیادی اصول (axiom)** ایک ایسا نقطۂ آغاز ہے جسے سب بغیر ثبوت کے قبول کرتے ہیں۔ ہمارے کھیل کا ایک بنیادی اصول ہے: *صفحے پر عدد 2 لکھا ہوا ہے۔*
- **قاعدہ (rule)** ایک ایسا قدم ہے جس کی اجازت ہو۔ ہمارے کھیل کا ایک قاعدہ ہے: *اگر صفحے پر کوئی عدد لکھا ہے تو آپ اس سے 3 بڑا عدد لکھ سکتے ہیں۔*
- **ثبوت (proof)** جائز اقدامات کا ایک سلسلہ ہے جو بنیادی اصولوں سے شروع ہوتا ہے۔ [2]

یہ رہا اس بات کا ثبوت کہ کھیل میں 14 لکھا جا سکتا ہے:

| سطر | عدد | اسے لکھنے کی اجازت کیوں ہے؟ |
| --- | --- | --- |
| 1 | 2 | بنیادی اصول |
| 2 | 5 | قاعدے کے مطابق، سطر 1 سے |
| 3 | 8 | قاعدے کے مطابق، سطر 2 سے |
| 4 | 11 | قاعدے کے مطابق، سطر 3 سے |
| 5 | 14 | قاعدے کے مطابق، سطر 4 سے |

کوئی بھی شخص خاص ذہانت کے بغیر اس ثبوت کو جانچ سکتا ہے۔ وہ ہر سطر کو دیکھتا ہے کہ اس میں یا تو بنیادی اصول لکھا ہے یا کسی پچھلی سطر سے 3 زیادہ۔ یہ بالکل پہلے باب میں اپنے دوست کے راستے کو جانچنے کی طرح ہے: پڑھیں، جمع کریں، کام ہو گیا۔ ریاضی میں ثبوت تلاش کرنے میں برسوں لگ سکتے ہیں؛ اسے جانچنا معمول کا کام ہے۔ [3]

اب کھیل کے بارے میں ایک سوال۔ کیا اس میں کبھی 10 لکھا جا سکتا ہے؟ آزمائیں: 2، 5، 8، 11۔ کھیل 10 سے آگے نکل گیا۔ حقیقت میں اس میں کبھی 10 نہیں لکھا جا سکے گا۔ کھیل میں لکھا جانے والا ہر عدد 3 سے تقسیم کرنے پر 2 باقی چھوڑتا ہے، کیونکہ 2 بھی ایسا ہی کرتا ہے، اور 3 جمع کرنے سے باقی بدلتا نہیں۔ 10 کو تقسیم کریں تو 1 باقی بچتا ہے۔ لہٰذا یہ جملہ درست ہے کہ ”کھیل میں کبھی 10 نہیں لکھا جائے گا۔“ [4] [5]

غور کریں کہ یہ سچائی کہاں سے آئی۔ کھیل کھیلنے سے نہیں: کھیل میں صرف اعداد لکھے جاتے ہیں، اور وہ ”کھیل میں کبھی 10 نہیں لکھا جائے گا“ جیسا جملہ بھی نہیں کہہ سکتا۔ ہم نے کھیل سے باہر کھڑے ہو کر اس پر سوچا اور یہ بات دیکھی۔ اس تصویر کو ذہن میں رکھیں: قواعد کے ایک مجموعے کے بارے میں ایک سچائی، جو قواعد سے باہر سے دکھائی دی۔ یہ چھوٹا کھیل اتنا سادہ ہے کہ اپنے بارے میں بات نہیں کر سکتا۔ گوڈل (Gödel) کی حیران کن دریافت یہ تھی کہ یہی بات ایسے قواعد کے ساتھ بھی ہوتی ہے جو اپنے بارے میں بات کرنے کے لیے کافی وسعت رکھتے ہیں۔

## حقیقی ریاضی میں ثبوت

حقیقی ریاضی زیادہ وسیع بنیادی اصولوں کے ساتھ یہی کھیل کھیلتی ہے۔ اس بیان کا ایک حقیقی ثبوت یہ ہے کہ ”دو جفت اعداد کا حاصلِ جمع جفت ہوتا ہے۔“ [6]

1. جفت عدد (even number) کسی غیر منفی صحیح عدد (whole number) کا دو گنا ہوتا ہے۔ ”جفت“ کا یہی مطلب ہے۔
2. لہٰذا دو جفت اعداد کو `2 × a` اور `2 × b` کی صورت میں لکھ سکتے ہیں، جہاں a اور b غیر منفی صحیح اعداد ہیں۔
3. ان کا حاصلِ جمع `2 × a + 2 × b` ہے، جو `2 × (a + b)` کے برابر ہے۔
4. `a + b` ایک غیر منفی صحیح عدد ہے، لہٰذا حاصلِ جمع بھی کسی ایسے عدد کا دو گنا ہے۔ یہ جفت ہے۔ [7]

چار مختصر قدم جفت اعداد کی ہر ممکن جوڑی کے لیے کافی ہیں۔ آپ کو پہلے 4 + 6، پھر 10 + 12، اور پھر دس لاکھ مزید مثالیں آزمانے کی ضرورت نہیں۔ یہی ثبوت کی طاقت ہے۔

دوسری مثال دو ہزار سال سے زیادہ پرانی ہے۔ **مفرد عدد (prime number)** صرف 1 اور خود اپنے آپ پر پورا تقسیم ہوتا ہے: 2، 3، 5، 7، 11، 13، وغیرہ۔ کیا مفرد اعداد کبھی ختم ہوتے ہیں؟ اقلیدس (Euclid) نے ثابت کیا کہ نہیں۔ مفرد اعداد کی کوئی بھی فہرست لیں، مثلاً 2، 3 اور 5۔ انہیں آپس میں ضرب دیں اور 1 جمع کریں: `2 × 3 × 5 + 1 = 31`۔ 31 کو فہرست کے کسی بھی مفرد عدد سے تقسیم کریں، ہمیشہ 1 باقی بچے گا۔ لہٰذا جو بھی مفرد عدد 31 کو پورا تقسیم کرتا ہے وہ فہرست میں نہیں ہے۔ یہی بات ہر فہرست کے لیے درست ہے، چاہے کتنی ہی طویل ہو: کوئی نہ کوئی مفرد عدد ہمیشہ رہ جاتا ہے۔ لہٰذا سب سے بڑا مفرد عدد موجود نہیں۔ [8] [9] [10]

## ایک سچائی جسے ابھی ثبوت درکار ہے

ہر سچائی کا ثبوت ابھی موجود نہیں۔ یہ ایک ایسا بیان ہے جس پر ماہرینِ ریاضی صدیوں سے غور کر رہے ہیں:

> **2 سے بڑا ہر جفت عدد دو مفرد اعداد کا حاصلِ جمع ہے۔**

آزمائیں: `4 = 2 + 2`، `6 = 3 + 3`، `8 = 3 + 5`، `10 = 5 + 5`، `12 = 5 + 7`، `100 = 3 + 97`۔ کمپیوٹروں نے چار ارب ارب (4 کے بعد اٹھارہ صفر) تک ہر جفت عدد جانچا ہے اور کوئی استثنا (exception) نہیں ملا۔ پھر بھی کسی نے اسے ثابت نہیں کیا۔ ممکن ہے اس سے آگے کسی جفت عدد کے لیے یہ بات درست نہ ہو۔ [11] [12]

اب ایک بات پر غور کریں۔ یہ بیان پہلے ہی درست ہے یا غلط۔ اگر درست ہے تو کسی ایک عدد کو جانچنے سے پہلے بھی درست تھا۔ اگر غلط ہے تو اس وقت بھی کوئی ایسا جفت عدد موجود ہے جو دو مفرد اعداد کا حاصلِ جمع نہیں، اگرچہ کسی نے اسے تلاش نہیں کیا۔ دونوں صورتوں میں سچائی ثبوت کا انتظار نہیں کرتی۔

کوئی نہیں جانتا کہ یہ بیان کبھی ثابت ہو سکے گا یا نہیں۔ گوڈل نے اس سے بھی زیادہ اہم بات دریافت کی: ایسے بیانات جو درست ہیں اور جو ہمارے پاس موجود قواعد سے *کبھی* ثابت نہیں ہو سکتے۔

## یقین کا ایک خواب

بیسویں صدی کے آغاز میں ماہرینِ ریاضی کو ایک بڑی امید تھی: بنیادی اصولوں اور قواعد کا ایسا ایک مجموعہ تلاش کرنا جو اعداد کے بارے میں *ہر* درست بیان ثابت کرنے کے لیے کافی ہو، اور کبھی کوئی غلط بیان ثابت نہ کرے۔ تب ریاضی کا ہر سوال کم از کم اصولی طور پر حل ہو سکتا تھا۔ اس زمانے کے سب سے بااثر ماہرِ ریاضی، ڈیوڈ ہلبرٹ (David Hilbert)، نے اس امید کو ایک نصب العین دیا: ”ہمیں جاننا چاہیے۔ ہم ضرور جانیں گے۔“ [13] [14]

انہوں نے یہ الفاظ ستمبر 1930 میں کونگس برگ (Königsberg) میں ایک اجلاس میں کہے۔ اسی شہر میں ایک دن پہلے، ایک چھوٹی سی کانفرنس میں، ویانا کے ایک خاموش طبع نوجوان ماہرِ منطق، کرٹ گوڈل، نے اس نتیجے کا اعلان کر دیا تھا جو اس خواب کو ختم کر دے گا۔ وہاں موجود لوگوں میں تقریباً کسی کو اس وقت اس کی سمجھ نہیں آئی۔ انہوں نے اسے اگلے سال، 1931 میں شائع کیا۔ [15]

## ایک پرانی پہیلی

گوڈل کے خیال کا آغاز ایک ایسی پہیلی سے ہوتا ہے جو ان سب باتوں سے پرانی ہے، جس پر قدیم یونان کے زمانے سے بحث ہوتی رہی ہے۔ یہ جملہ پڑھیں: [16]

> **یہ جملہ غلط ہے۔**

آہستہ آہستہ، ایک ایک صورت پر غور کریں۔

- **فرض کریں یہ درست ہے۔** تب اس کی کہی ہوئی بات درست ہے۔ یہ کہتا ہے کہ یہ غلط ہے۔ لہٰذا یہ غلط ہے۔
- **فرض کریں یہ غلط ہے۔** تب اس کی کہی ہوئی بات درست نہیں۔ یہ کہتا ہے کہ یہ غلط ہے، اور یہ بات درست نہیں، لہٰذا یہ غلط نہیں۔ یہ درست ہے۔

ہر جواب دوسرے جواب میں بدل جاتا ہے۔ بجلی کے ایسے بٹن کا تصور کریں جس کی تاریں اس طرح جڑی ہوں کہ اسے آن کرنے سے آف ہو جائے اور آف کرنے سے آن۔ یہ کبھی کسی ایک حالت میں نہیں رہ سکے گا۔ جملہ بھی اسی بٹن جیسا ہے: یہ کبھی کسی ایک حالت پر نہیں ٹھہرتا۔

مسئلہ کہاں سے پیدا ہوتا ہے؟ جملے کے اپنے بارے میں بات کرنے سے نہیں۔ اس میں کوئی حرج نہیں۔ کتب خانے میں ہر کتاب کو ایک نمبر دیا جاتا ہے۔ فرض کریں 4512 نمبر کی کتاب کے اندر ایک صفحے پر لکھا ہے: ”کتاب نمبر 4512 میں 100 سے کم صفحات ہیں۔“ یہ جملہ اسی کتاب کے بارے میں بات کرتا ہے جس میں چھپا ہے، اور یہ یا تو درست ہے یا غلط: صفحات گن لیں۔ مسئلہ صرف تب شروع ہوتا ہے جب کوئی جملہ اپنے بارے میں بات بھی کرے *اور* اپنے درست ہونے کی نفی بھی کرے۔

یہی الجھن جملے کے بغیر بھی پیدا کی جا سکتی ہے۔ ایک پرانی کہانی میں گاؤں کا ایک نائی ہے جو گاؤں کے ہر اس مرد کی حجامت کرتا ہے جو اپنی حجامت خود نہیں کرتا، اور کسی دوسرے کی نہیں۔ نائی کی حجامت کون کرتا ہے؟ [17]

- اگر وہ اپنی حجامت خود کرتا ہے تو وہ ان مردوں میں سے ہے جو اپنی حجامت خود کرتے ہیں، اور نائی ایسے کسی مرد کی حجامت نہیں کرتا۔ لہٰذا وہ نہیں کرتا۔
- اگر وہ اپنی حجامت خود نہیں کرتا تو وہ ان مردوں میں سے ہے جن کی حجامت نائی کرتا ہے۔ لہٰذا وہ کرتا ہے۔

اس بار ایک راستہ نکلتا ہے: ایسا نائی موجود ہی نہیں ہو سکتا۔ اس کی بیان کردہ خصوصیات میں تضاد ہے، اس لیے دنیا میں کوئی ان پر پورا نہیں اتر سکتا۔ یہ ریاضی کے سب سے کارآمد طریقوں میں سے ایک ہے، جسے **تضاد کے ذریعے ثبوت (proof by contradiction)** کہتے ہیں: فرض کریں کوئی چیز موجود ہے، اقدامات پر چلیں، تضاد تک پہنچیں، اور نتیجہ اخذ کریں کہ وہ موجود نہیں ہو سکتی۔ گوڈل ابھی اسے استعمال کریں گے، اور ٹیورنگ باب 4 میں۔ [18] [19]

گوڈل نے پہیلی میں ایک لفظ بدل دیا۔ *غلط* کے بجائے انہوں نے *ثابت نہیں کیا جا سکتا* استعمال کیا۔

## پہیلی

> **پہیلی۔** فرض کریں قواعد کا ایک مجموعہ کبھی کوئی غلط بات ثابت نہیں کرتا۔ یہ ایک بیان ہے:
>
> **”اس بیان کو ان قواعد سے ثابت نہیں کیا جا سکتا۔“**
>
> کیا قواعد اسے ثابت کر سکتے ہیں؟ اور اگر نہیں کر سکتے تو کیا یہ درست ہے یا غلط؟ آگے پڑھنے سے پہلے چند منٹ سوچیں۔

گوڈل نے اس خیال کو ٹھیک ٹھیک بیان کرنے کے لیے ایک ذہین طریقہ اختیار کیا۔ پھر کتب خانے کی مثال لیں۔ جب ہر کتاب کا نمبر ہو، تو کوئی صفحہ اس نمبر کے ذریعے کسی کتاب کے بارے میں بات کر سکتا ہے، یہاں تک کہ اس کتاب کے بارے میں بھی جس میں وہ خود چھپا ہے۔ گوڈل نے ہر بیان اور ہر ثبوت کو ایک عدد دیا، جیسے کوئی کوڈ۔ تب *اعداد کے بارے میں* ایک بیان دراصل *ثبوتوں کے بارے میں* بھی ہو سکتا تھا، یہاں تک کہ اپنے بارے میں بھی۔ عام حساب کے اندر انہوں نے ایک ایسا بیان بنایا جو مفہوم کے اعتبار سے کہتا ہے: ”اس بیان کو ان قواعد سے ثابت نہیں کیا جا سکتا۔“ [20] [21]

اب فرض کریں قواعد کبھی کوئی غلط بات ثابت نہیں کرتے۔ دونوں صورتوں پر غور کریں۔

- **فرض کریں اسے ثابت کیا جا سکتا ہے۔** تب قواعد نے ایک ایسا بیان ثابت کیا ہے جو کہتا ہے کہ اسے ثابت نہیں کیا جا سکتا۔ قواعد نے ایک غلط بات ثابت کی ہے۔ مگر ہم نے فرض کیا تھا کہ وہ کبھی ایسا نہیں کرتے۔ لہٰذا یہ صورت ناممکن ہے۔
- **لہٰذا اسے ثابت نہیں کیا جا سکتا۔** مگر یہ تو عین وہی بات ہے جو بیان کہتا ہے۔ لہٰذا اس کی کہی ہوئی بات درست ہے۔

بیان **درست ہے**، اور قواعد **اسے ثابت نہیں کر سکتے**۔

دونوں کو ساتھ رکھیں۔ ”یہ جملہ غلط ہے“ درست سے غلط اور غلط سے درست میں بدلتا رہتا ہے، اور کبھی ٹھہرتا نہیں۔ ”اس بیان کو ثابت نہیں کیا جا سکتا“ فوراً ایک حالت پر ٹھہر جاتا ہے: درست، مگر ان قواعد سے ناقابلِ اثبات (unprovable)۔ فرق اس ایک لفظ کا ہے جو گوڈل نے بدلا۔ ”غلط“ اور ”ثابت نہیں کیا جا سکتا“ ایک ہی بات نہیں۔ ایک غلط بیان اور ایک درست بیان ایک ہی جملہ نہیں ہو سکتے، اسی لیے پہلی پہیلی کا کوئی جواب نہیں۔ لیکن ایک ایسا درست بیان جہاں تک قواعد نہیں پہنچ سکتے، کوئی تضاد نہیں۔ اس کا مطلب صرف یہ ہے کہ قواعد ہر سچائی تک نہیں پہنچتے، بالکل جیسے چھوٹے کھیل میں کبھی 10 نہیں لکھا جا سکتا تھا۔ [22]

تھیورم (theorem) اپنی مکمل صورت میں، جسے بارکلے روزر (Barkley Rosser) نے 1936 میں مزید نکھارا، قواعد سے اس سے بھی کم تقاضا کرتا ہے: اتنا کافی ہے کہ ان میں کبھی تضاد نہ ہو۔ سادہ الفاظ میں، قواعد کا کوئی بھی مجموعہ جسے لکھا اور مرحلہ وار جانچا جا سکے، جو تضاد سے پاک (consistent) ہو، اور عام حساب کے لیے کافی وسعت رکھتا ہو، ایسے درست بیانات رکھتا ہے جنہیں وہ ثابت نہیں کر سکتا۔ [23] [24]

## کیا ہم یہ خلا پُر کر سکتے ہیں؟

فطری جواب یہ ہے: تو اس بیان کو ایک نئے قاعدے کے طور پر شامل کر دیں۔

آپ ایسا کر سکتے ہیں۔ مگر قواعد کا نیا، وسیع تر مجموعہ پھر تضاد سے پاک ہے اور حساب کے لیے کافی وسعت رکھتا ہے، اس لیے گوڈل کا طریقہ ایک نیا بیان بناتا ہے جسے *یہ* مجموعہ ثابت نہیں کر سکتا۔ اسے شامل کریں تو ایک اور سامنے آتا ہے۔ آپ چاہے کتنے ہی قواعد شامل کریں، جب تک فہرست کو مرحلہ وار جانچا جا سکتا ہے، ہمیشہ کوئی درست بیان باقی رہ جاتا ہے۔ [25] [26]

ایسے ہر بیان کو قواعد کے ایک وسیع تر مجموعے سے ثابت کیا جا سکتا ہے۔ گوڈل نے دکھایا کہ قواعد کا کوئی ایک مجموعہ ان سب کو ثابت نہیں کرتا۔

یہ ایسا فرق نہیں جسے زیادہ کوشش سے ختم کیا جا سکے، جیسے کسی بہتر طریقے سے شاید ایک دن پہلے باب کا فرق ختم ہو جائے۔ یہ ثابت شدہ ہے، اور مستقل ہے۔ [27]

## تین دائروں کی طرف واپسی

پہلے باب میں آپ تین باتوں سے ملے: جو ہم تیزی سے تلاش کر سکتے ہیں، جو تیزی سے جانچ سکتے ہیں، اور جو سچ ہے۔

ثبوت درمیانی دائرے میں آتا ہے۔ ثبوت ایسی چیز ہے جسے آپ ایک ایک قدم پر جانچ سکتے ہیں، جیسے کوئی راستہ۔ کچھ ثبوت تلاش کرنا بہت مشکل ہے، مگر تلاش ہو جانے کے بعد انہیں جانچنا معمول کا کام ہے۔ [28]

پہلے باب نے پوچھا کہ کیا *تلاش کرنا* واقعی *جانچنے* سے مشکل ہے، اور کوئی نہیں جانتا۔ گوڈل نے اگلے فرق کے بارے میں ایک مختلف سوال کا جواب دیا: کیا ہر *درست بات* کو ثبوت سے *جانچا* جا سکتا ہے؟ نہیں۔ ان کے بیان کے لیے مشکل یہ نہیں کہ ثبوت تلاش کرنا دشوار ہے۔ ان قواعد کے ساتھ تلاش کرنے کے لیے کوئی ثبوت موجود ہی نہیں۔

یوں یہ دائرے واقعی مختلف ہیں (تعارف میں شکل I.1)۔ جو تیزی سے تلاش کیا جا سکتا ہے، وہ اس کے اندر ہے جسے جانچا جا سکتا ہے، اور یہ دونوں اس کے اندر ہیں جو سچ ہے۔ جسے تیزی سے جانچا جا سکتا ہے کیا اسے تیزی سے تلاش بھی کیا جا سکتا ہے، کوئی نہیں جانتا۔ یہ بات ثابت شدہ ہے کہ ثبوت سے جس قدر جانچا جا سکتا ہے، سچائی اس سے وسیع ہے۔ [29]

## گوڈل نے کیا نہیں کہا

ایسے حیران کن نتائج کو ان کی حد سے آگے لے جانا آسان ہے۔ تین تنبیہات:

- اس کا یہ مطلب **نہیں** کہ سب کچھ غیر یقینی ہے۔ ریاضی کا بیشتر حصہ ثابت شدہ ہے، اور وہ ثبوت برقرار ہیں۔
- اس کا یہ مطلب **نہیں** کہ یہ سچائیاں ہماری سمجھ سے باہر ہیں۔ آپ نے ابھی سمجھا ہے کہ ان میں سے ایک کیوں درست ہے۔
- یہ خدا کے بارے میں کچھ **ثابت نہیں** کرتا۔ یہ ایک بالکل مخصوص بات کہتا ہے: ریاضی میں سچائی کا دائرہ اس سے وسیع ہے جو قواعد کا کوئی ایک مجموعہ ثابت کر سکتا ہے۔ [30]

مگر دونوں صورتوں کے استدلال کو دوبارہ دیکھیں۔ ہم نے کہا کہ بیان درست ہے *اگر قواعد کبھی کوئی غلط بات ثابت نہیں کرتے*۔ ہمیں اپنے قواعد کے بارے میں یہ کیسے معلوم ہے؟ کیا قواعد اپنے بارے میں یہ بات ثابت کر سکتے ہیں؟

*جوابات کتابچے کے آخر میں ہیں۔*

## جوابات (جوابات کے صفحے کے لیے)

- پہیلی۔ نہیں، قواعد اسے ثابت نہیں کر سکتے۔ اگر کرتے تو ایک ایسا بیان ثابت کرتے جو کہتا ہے کہ اسے ثابت نہیں کیا جا سکتا، جو غلط ہوتا، اور ہم نے فرض کیا تھا کہ قواعد کبھی کوئی غلط بات ثابت نہیں کرتے۔ لہٰذا اسے ثابت نہیں کیا جا سکتا، اور یہ عین وہی بات ہے جو یہ کہتا ہے: یہ درست ہے۔ یہ بات قواعد کے ہر ایسے مجموعے کے لیے برقرار ہے جسے مرحلہ وار جانچا جا سکتا ہو، جو تضاد سے پاک ہو، اور حساب کے لیے کافی وسعت رکھتا ہو۔ ”یہ جملہ غلط ہے“ کے برعکس یہ کوئی منطقی الجھن (paradox) نہیں: ”ثابت نہیں کیا جا سکتا“ اور ”غلط“ مختلف باتیں ہیں، اور ان کا فرق ہی اصل نکتہ ہے۔
- چھوٹا کھیل۔ اس میں 2، 5، 8، 11، 14، وغیرہ لکھے جاتے ہیں: ہر وہ عدد جو 3 سے تقسیم کرنے پر 2 باقی چھوڑتا ہے۔ اس میں کبھی 10 نہیں لکھا جاتا، جو 1 باقی چھوڑتا ہے۔ [31] [32]

---

## Translator’s notes (editorial — not for print)

| # | Place (heading, paragraph) | Type | English | Urdu used | Doubt or options |
| --- | --- | --- | --- | --- | --- |
| 1 | تین الفاظ: بنیادی اصول، قاعدہ، ثبوت, block 2 | TERM | axiom; rule; proof | بنیادی اصول؛ قاعدہ؛ ثبوت | Approved choices replace the older glossary; English parentheses in definitions. |
| 2 | تین الفاظ: بنیادی اصول، قاعدہ، ثبوت, block 3 | TERM | axiom; rule; proof | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 3 | تین الفاظ: بنیادی اصول، قاعدہ، ثبوت, block 6 | TERM | route | راستہ | Original repository provisional route term; retained from master glossary. |
| 4 | تین الفاظ: بنیادی اصول، قاعدہ، ثبوت, block 7 | PUZZLE | 2 mod 3; 10 leaves 1 | 2 باقی؛ 1 باقی | Verified 2,5,8,11,14; 10 mod 3 = 1; adding 3 preserves remainder 2. |
| 5 | تین الفاظ: بنیادی اصول، قاعدہ، ثبوت, block 7 | TERM | remainder | باقی | Repository proposed باقی; check mathematical context. |
| 6 | حقیقی ریاضی میں ثبوت, block 1 | MEANING | two even numbers; whole number | جفت عدد؛ غیر منفی صحیح عدد | English uses whole number (non-negative), though negative even integers exist. Scope preserved; author may wish to clarify. |
| 7 | حقیقی ریاضی میں ثبوت, block 2 | TERM | even number; whole number | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 8 | حقیقی ریاضی میں ثبوت, block 4 | NAME | Euclid | اقلیدس | Standard Urdu spelling; confirm. Source definition of prime omits explicit greater-than-1 condition, retained without silently fixing. |
| 9 | حقیقی ریاضی میں ثبوت, block 4 | TERM | remainder | باقی | Repository proposed باقی; check mathematical context. |
| 10 | حقیقی ریاضی میں ثبوت, block 4 | TERM | prime number; Euclid | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 11 | ایک سچائی جسے ابھی ثبوت درکار ہے, block 3 | PUZZLE | Goldbach examples; 4 followed by 18 zeros | چار ارب ارب؛ اٹھارہ صفر | All six sums verified; numerical bound copied, not independently source-verified. |
| 12 | ایک سچائی جسے ابھی ثبوت درکار ہے, block 3 | TERM | exception | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 13 | یقین کا ایک خواب, block 1 | NAME | David Hilbert | ڈیوڈ ہلبرٹ | Confirm spelling and historical quotation before print. |
| 14 | یقین کا ایک خواب, block 1 | TERM | David Hilbert | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 15 | یقین کا ایک خواب, block 2 | NAME | Königsberg; Vienna; Kurt Gödel | کونگس برگ؛ ویانا؛ کرٹ گوڈل | Confirm spellings. |
| 16 | ایک پرانی پہیلی, block 1 | PUZZLE | This sentence is false | یہ جملہ غلط ہے | Approved glossary uses غلط rather than جھوٹا; both cases still reverse truth value. |
| 17 | ایک پرانی پہیلی, block 7 | PUZZLE | barber who shaves exactly those who do not shave themselves | گاؤں کا نائی | Both cases retained; restriction no one else is explicit. |
| 18 | ایک پرانی پہیلی, block 9 | TERM | route | راستہ | Original repository provisional route term; retained from master glossary. |
| 19 | ایک پرانی پہیلی, block 9 | TERM | proof by contradiction | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 20 | پہیلی, block 2 | TERM | self-reference; code | اپنے بارے میں؛ کوڈ | Concept explained directly; no extra technical definition inserted. |
| 21 | پہیلی, block 2 | TERM | lock code / code | کوڈ | Older glossary has provisional lock-code wording; preserve technical code where relevant. |
| 22 | پہیلی, block 6 | TERM | unprovable | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 23 | پہیلی, block 7 | NAME | Barkley Rosser | بارکلے روزر | Confirm spelling. The source shifts from soundness assumption in toy argument to consistency in the Rosser result; preserve and obtain mathematical review. |
| 24 | پہیلی, block 7 | TERM | theorem; Barkley Rosser; consistent | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |
| 25 | کیا ہم یہ خلا پُر کر سکتے ہیں؟, block 2 | MEANING | the new, larger set of rules is again free of contradiction | نیا، وسیع تر مجموعہ پھر تضاد سے پاک ہے | Source assumes the added statement maintains consistency; mathematical reviewer should confirm formulation. |
| 26 | کیا ہم یہ خلا پُر کر سکتے ہیں؟, block 2 | TERM | remainder | باقی | Repository proposed باقی; check mathematical context. |
| 27 | کیا ہم یہ خلا پُر کر سکتے ہیں؟, block 4 | STANDING | proven and permanent | ثابت شدہ، اور مستقل | Not a P vs NP claim. |
| 28 | تین دائروں کی طرف واپسی, block 2 | TERM | route | راستہ | Original repository provisional route term; retained from master glossary. |
| 29 | تین دائروں کی طرف واپسی, block 4 | STANDING | Standing / beyond phrase | See text | Keep mathematical, analogical and faith claims at their source strength; do not merge these labels. |
| 30 | گوڈل نے کیا نہیں کہا, block 2 | STANDING | Standing / beyond phrase | See text | Keep mathematical, analogical and faith claims at their source strength; do not merge these labels. |
| 31 | جوابات (جوابات کے صفحے کے لیے), block 1 | TERM | remainder | باقی | Repository proposed باقی; check mathematical context. |
| 32 | جوابات (جوابات کے صفحے کے لیے), block 1 | TERM | paradox | See parenthetical English glosses in text. | Master glossary or NEW explanatory term/name; English supplied at first specialised occurrence. Review spelling and register. |

## Self-check (draft)

1. Yes — source heading count 11; draft 11. Body, lists and tables translated in source order; writer comments and Claims to verify intentionally excluded. Final paragraph-level bilingual proofread pending.
2. Draft review: standing and hedges preserved; see STANDING rows 27, 29, 30 and MEANING/TONE rows 4, 6, 11, 16, 17, 25.
3. Draft review: glossary distinctions retained; natural face recognition kept where explicitly used by source. See TERM rows 1, 2, 3, 5, 7, 9, 10, 12, 14, 18, 19, 20, 21, 22, 24, 26, 28, 31, 32.
4. Yes, as applicable; source wording and contextual distinctions retained.
5. Yes — Quran reference sequences compared including ranges (0 references). No Arabic ayah quotation or independent verse translation added; QURAN rows none require scholar review.
6. Draft check: Little game, examples and sums recomputed; self-reference reviewed. External numerical claims and dates not independently verified. See relevant notes.
7. Yes — AI retained, prohibited translated form not used in manuscript.
8. Yes — no new civilisational comparison or anti-science argument introduced.
9. Draft review — approved master glossary takes precedence. Provisional terms and recorded choices are listed (TERM rows 1, 2, 3, 5, 7, 9, 10, 12, 14, 18, 19, 20, 21, 22, 24, 26, 28, 31, 32); exhaustive independent glossary audit pending.
10. Draft review — complex terms glossed in English at their first specialised occurrence where practical; precise Urdu prioritised. Final bilingual proofreading required, not a print-ready sign-off.
