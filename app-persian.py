html_content = """<!DOCTYPE html>
<html dir="rtl" lang="fa">
<head>
<meta charset="UTF-8">
<style>
    @page {
        size: A4;
        margin: 15mm 20mm;
        background-color: #faf9f7;
    }
    body {
        font-family: Tahoma, Arial, sans-serif;
        color: #2b2b2b;
        line-height: 1.6;
        font-size: 9.5pt;
        background: #faf9f7;
        margin: 0;
        padding: 0;
    }
    * { box-sizing: border-box; }
    .header {
        text-align: center;
        margin-bottom: 20px;
        padding-bottom: 15px;
        border-bottom: 1px solid #d3cabd;
    }
    .header h1 {
        font-size: 22pt;
        margin: 0;
        color: #1a1a1a;
    }
    .header .subtitle {
        font-size: 11pt;
        color: #555;
        margin-top: 5px;
    }
    .contact-info {
        display: block;
        text-align: center;
        margin-top: 10px;
        font-size: 8.5pt;
        color: #444;
        line-height: 1.8;
    }
    .contact-info span {
        display: inline-block;
        margin: 0 5px;
    }
    .section-title {
        font-size: 13pt;
        color: #2c3e50;
        border-bottom: 2px solid #34495e;
        padding-bottom: 4px;
        margin-top: 20px;
        margin-bottom: 12px;
        font-weight: bold;
        page-break-after: avoid;
    }
    .item-title {
        font-size: 10.5pt;
        font-weight: bold;
        color: #222;
        margin-top: 12px;
        margin-bottom: 2px;
        page-break-after: avoid;
    }
    .item-meta {
        font-size: 9pt;
        color: #666;
        margin-bottom: 6px;
        font-style: italic;
        page-break-after: avoid;
    }
    .summary {
        background-color: #f1ede6;
        padding: 12px 15px;
        border-right: 4px solid #34495e;
        text-align: justify;
        margin-bottom: 15px;
        font-size: 9.5pt;
    }
    ul {
        margin-top: 3px;
        margin-bottom: 10px;
        padding-inline-start: 25px;
    }
    li {
        margin-bottom: 5px;
        text-align: justify;
    }
    .skills-container {
        display: table;
        width: 100%;
        margin-bottom: 10px;
    }
    .skills-col {
        display: table-cell;
        width: 50%;
        vertical-align: top;
    }
    .cert-item {
        margin-bottom: 10px;
    }
    .cert-category {
        font-weight: bold;
        color: #2980b9;
        margin-bottom: 3px;
        page-break-after: avoid;
    }
    .cert-list {
        margin: 0;
        padding-inline-start: 20px;
    }
</style>
</head>
<body>
    <div class="header">
        <h1>علیرضا یونسی</h1>
        <div class="subtitle">دانشجوی حقوق، پژوهشگر حقوقی پیشگام در فناوری و تازه‌کار در فلسفه کانت</div>
        <div class="contact-info">
            <span>📍 شیراز، ایران</span> |
            <span>✉️ alireza.yoonesi78@gmail.com</span> |
            <span>✉️ me@ayoonesi.ir</span><br>
            <span>🔗 linkedin.com/in/ayoonesi</span> |
            <span>🐙 github.com/ayoonesi</span><br>
            <span>🌐 وب‌سایت‌های انگلیسی: en.ayoonesi.ir | ayoonesi.blogspot.com</span><br>
            <span>🌐 وب‌سایت‌های فارسی: fa.ayoonesi.ir | ayoonesii.blogspot.com</span>
        </div>
    </div>

    <div class="summary">
        یک متخصص حقوقی چندبعدی با تخصص در حقوق خصوصی، تجارت بین‌الملل، و حل و فصل جایگزین اختلافات (ADR)، با پیش‌زمینه‌ای پایه‌ای در مهندسی برق و توسعه نرم‌افزار. علاقه‌مند به کاوش در تقاطع حقوق، فناوری‌های نوظهور، و بازارهای بین‌المللی. و البته فلسفه (ایده‌آلیسم آلمانی).
    </div>

    <div class="section-title">مهارت‌های کلیدی</div>
    <div class="skills-container">
        <div class="skills-col">
            <ul>
                <li>حقوق خصوصی و حقوق تعهدات</li>
                <li>تجارت بین‌الملل و حل و فصل جایگزین اختلافات (ADR)</li>
                <li>پایتون (Django, Flask, FastAPI)</li>
            </ul>
        </div>
        <div class="skills-col">
            <ul>
                <li>فناوری حقوقی (Legal Tech) و هوش مصنوعی</li>
                <li>پژوهش آکادمیک و ترجمه</li>
                <li>تفکر انتقادی و تحلیلی</li>
            </ul>
        </div>
    </div>

    <div class="section-title">تجربه کاری</div>
    
    <div class="item-title">موسسه خبره داوران (CIArb)</div>
    <div class="item-meta">عضو دانشجویی | آگوست ۲۰۲۴ - تاکنون</div>
    <ul>
        <li>مشارکت با یک نهاد حرفه‌ای جهانی پیشرو که به ارتقای بالاترین استانداردها در حل و فصل موثر اختلافات بین‌المللی اختصاص دارد.</li>
        <li>بیشتر در حال مطالعه نشریات آن‌ها هستم. علاقه اصلی من به مجله The Resolver بود.</li>
    </ul>

    <div class="item-title">بنیاد نرم‌افزار جنگو (Django Software Foundation)</div>
    <div class="item-meta">توسعه‌دهنده پایتون | می ۲۰۲۱ - تاکنون</div>
    <ul>
        <li>توسعه و نگهداری سیستم‌های بک‌اند با استفاده از معماری‌های جنگو (Django)، فلسک (Flask) و FastAPI، و به کارگیری منطق قوی و تفکر ساختاری برای حل چالش‌های فنی پیچیده.</li>
    </ul>

    <div class="item-title">دانشگاه شیراز</div>
    <div class="item-meta">دستیار آموزشی کارشناسی (برنامه‌نویسی C++) | ژانویه ۲۰۲۱ - می ۲۰۲۱</div>
    <ul>
        <li>آموزش منطق پیچیده برنامه‌نویسی به دانشجویان کارشناسی، مدیریت تصحیح تکالیف، و تسهیل جلسات حل مسئله تعاملی.</li>
    </ul>

    <div class="section-title">تحصیلات</div>
    
    <div class="item-title">دانشگاه آزاد اسلامی، واحد شیراز</div>
    <div class="item-meta">گرایش: حقوق تعهدات / حقوق خصوصی | ۲۰۲۲ - ۲۰۲۶</div>
    <ul>
        <li>در حال حاضر تمام‌وقت و با جدیت در حال مطالعه برای آزمون ورودی کارشناسی ارشد (LL.M.) هستم.</li>
        <li>تمام کتاب‌های قانون مدنی نوشته پروفسور کاتوزیان (بین ۱۵ تا ۲۰ کتاب، که چندان آسان نیست)، پروفسور شهیدی (۵ کتاب در حقوق تعهدات) و برخی از آثار پروفسور جعفری لنگرودی را به پایان رسانده‌ام. آثار پروفسور جعفری سخت‌ترین بود، توصیه نمی‌کنم.</li>
    </ul>

    <div class="item-title">دانشگاه شیراز</div>
    <div class="item-meta">مدرک کارشناسی (ناتمام)، مهندسی برق، الکترونیک و مخابرات | ۲۰۱۹ - ۲۰۲۱</div>
    <ul>
        <li>رتبه حدود ۵۰۰ در کنکور سراسری.</li>
    </ul>

    <div class="section-title">پروژه‌ها و علایق شخصی</div>
    
    <div class="item-title">پژوهش‌های فلسفی و آکادمیک</div>
    <ul>
        <li><strong>ایده‌آلیسم آلمانی (هدف ۲۰۲۶):</strong> اختصاص سال ۲۰۲۶ به تحلیل عمیق و ساختاری و مطالعه جامع آثار کانت و هگل.</li>
        <li><strong>وبلاگ‌نویسی فعال و تحلیل:</strong> انتشار مقالات میان‌رشته‌ای، از جمله تحلیل مفهومی اصول فقه و تحلیل‌های یونگی از متون تاریخی نظیر تاریخ بیهقی.</li>
    </ul>

    <div class="item-title">ترجمه آکادمیک و ابزارهای مدرن</div>
    <ul>
        <li>ترجمه متون پیچیده آکادمیک و حقوقی به زبان انگلیسی، با استفاده از مدل‌های زبانی بزرگ (مانند جمنای - Gemini) برای بهبود روند ترجمه و تضمین دقت بالای زبانی.</li>
    </ul>

    <div class="item-title">کشاورزی و پایداری</div>
    <ul>
        <li>مشارکت فعال در کشاورزی و کارهای عملی زراعی، حفظ ارتباط ریشه‌دار با طبیعت و شیوه‌های پایدار به عنوان نقطه تعادلی در برابر فعالیت‌های دیجیتالی و حقوقی. اگرچه ممکن است اصیل به نظر نرسد، اما اصرار دارم که هست.</li>
    </ul>

    <div class="item-title">مهندسی نرم‌افزار، اتوماسیون و سایر موارد</div>
    <ul>
        <li>نگهداری مخازن متن‌باز فعال در توسعه ابزارهای مبتنی بر پایتون، از جمله ربات‌های تلگرامی، خزنده‌های وب (Scrapers) سفارشی برای دور زدن محدودیت‌های پرداخت، و زیرساخت‌های وب شخصی (Hugo, Nginx).</li>
        <li><strong>اقتصاد کلان و انتخاب عمومی:</strong> نگارش مقالات تحلیلی در بررسی اقتصاد اتریشی، نظریه ترجیح زمانی نرخ بهره، مکانیسم‌های اقتصاد سیاسی قانون اساسی، و اثرات اجتماعی-سیاسی مالی‌سازی مسکن.</li>
        <li>تعامل عمیق با ادبیات کلاسیک (حافظ، دانته، سنکا) و سینمای واقع‌گرایانه کارگردانانی چون لارس فون تریه و کریستوف کیشلوفسکی.</li>
        <li>علاوه بر مطالعه فراوان، گاهی زیاد هم می‌نویسم. در ژانرهای مختلف. اگر علاقه‌مند هستید، وبلاگ‌های من آماده بازدید هستند.</li>
    </ul>
    
    <div class="item-title">هوش مصنوعی و یادگیری ماشین (یادداشت فیدیبو)</div>
    <ul>
        <li>توجه: تعداد کتاب‌های علامت‌گذاری شده به عنوان "خوانده شده" (۷۰۵ عنوان) نمی‌تواند کاملا درست باشد. این یا یک باگ است یا صرفاً تعداد کتاب‌هایی است که همزمان باز کرده‌ام. با این حال، استمرار مطالعه ۸۷۱ روزه متوالی چیزی است که به آن افتخار می‌کنم.</li>
    </ul>

    <div class="section-title">گواهینامه‌های منتخب</div>
    
    <div class="cert-item">
        <div class="cert-category">دانشگاه ییل (Yale)</div>
        <ul class="cert-list">
            <li>بازارهای مالی (با افتخار) - پروفسور رابرت جی. شیلر</li>
            <li>حقوق قراردادهای آمریکا - پروفسور ایان ایرز</li>
        </ul>
    </div>
    
    <div class="cert-item">
        <div class="cert-category">حقوق تجارت بین‌الملل (UNCITRAL)</div>
        <ul class="cert-list">
            <li>مقدمه‌ای بر کمیسیون حقوق تجارت بین‌الملل سازمان ملل متحد</li>
            <li>داوری تجاری بین‌المللی آنسیترال و چارچوب میانجی‌گری</li>
            <li>متون آنسیترال در زمینه تدارکات عمومی و مشارکت‌های عمومی-خصوصی (PPPs)</li>
        </ul>
    </div>

    <div class="cert-item">
        <div class="cert-category">سازمان تجارت جهانی (WTO) و سازمان جهانی مالکیت فکری (WIPO)</div>
        <ul class="cert-list">
            <li>اهداف، قوانین و عملکرد موافقتنامه خریدهای دولتی (GPA 2012) و سازمان تجارت جهانی در ۱۰ دقیقه</li>
            <li>مقدمه‌ای بر معاهده همکاری ثبت اختراع و استفاده از اطلاعات ثبت اختراع</li>
            <li>مقدمه‌ای بر مالکیت فکری</li>
        </ul>
    </div>

    <div class="cert-item">
        <div class="cert-category">مرکز تجارت بین‌المللی (ITC)</div>
        <ul class="cert-list">
            <li>مقدمه‌ای بر قراردادهای برون‌مرزی و تجارت الکترونیک</li>
            <li>حمایت‌گری و اصلاح سیاست‌های تجاری و مدیریت مشتری برای نهادهای حمایت از تجارت</li>
        </ul>
    </div>

    <div class="cert-item">
        <div class="cert-category">مطالعات حقوقی دکترینال، مالی و اقتصاد کلان</div>
        <ul class="cert-list">
            <li>مطالعه مقدماتی حقوق و متون حقوقی آلمان (دانشگاه تهران)</li>
            <li>حقوق شرکت‌های بریتانیا در بستر (دانشگاه آزاد انگلستان)</li>
            <li>کارگاه آموزش جامع مشاور حقوقی: تنظیم قرارداد (موسسه دادبانان)</li>
            <li>مدرسه ملی انتخابات (شورای نگهبان و دانشگاه شیراز)</li>
            <li>مقدمه‌ای بر حقوق بشردوستانه بین‌المللی (ICRC)</li>
            <li>مالیه شرکتی (دانشگاه کلمبیا) و تجارت بین‌الملل (دانشگاه جورج میسون)</li>
            <li>تاریخ اقتصادی اتحاد جماهیر شوروی</li>
            <li>سایر موارد شامل: مالیه پایدار، سیاست‌گذاری و حاکمیت؛ علم داده، تحلیل و برنامه‌نویسی.</li>
        </ul>
    </div>
</body>
</html>
"""

with open('resume.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

from weasyprint import HTML
HTML('resume.html').write_pdf('Alireza_Yoonesi_Resume_Persian.pdf')
print("Successfully generated Alireza_Yoonesi_Resume_Persian.pdf")