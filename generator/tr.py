# Тексты: ru, en, ro
L=['ru','en','ro']; NAME={'ru':'Русский','en':'English','ro':'Română'}
T={
'desc':('Маленькие программы для Windows на Rust и помощник для работы со сценическим светом.','Small Windows apps in Rust and a helper for stage lighting work.','Programe mici pentru Windows, scrise în Rust, și un ajutor pentru lumini de scenă.'),
'b1':('Маленькие программы для Windows на Rust','Small Windows apps in Rust','Programe mici pentru Windows, în Rust'),
'b2':('и помощник для работы со сценическим светом','and a helper for stage lighting work','și un ajutor pentru lumini de scenă'),
'lead':('Делаю маленькие программы для Windows на Rust и помощник для тех, кто работает со сценическим светом.','I make small Windows apps in Rust and a helper for people who work with stage lighting.','Fac programe mici pentru Windows, în Rust, și un ajutor pentru cei care lucrează cu lumini de scenă.'),
'gh':('Открыть GitHub','Open GitHub','Deschide GitHub'),
'share':('Поделиться','Share','Distribuie'),
'dl':('Скачать QR-код','Download QR code','Descarcă codul QR'),
'copied':('Ссылка скопирована','Link copied','Link copiat'),
'apps':('Программы','Apps','Programe'),
'give':('Поддержать','Support','Susține'),
'need':('Мне нужна ваша поддержка. Если программы вам пригодились, помогите любой суммой.','I need your support. If my apps have been useful to you, any amount helps.','Am nevoie de sprijinul vostru. Dacă programele mele v-au fost de folos, orice sumă ajută.'),
'usdt':('Принимаю USDT в сети TRON (TRC-20). Отправляйте только через эту сеть: перевод нельзя отменить.','I accept USDT on the TRON network (TRC-20). Send only through this network: transfers cannot be reversed.','Accept USDT în rețeaua TRON (TRC-20). Trimiteți doar prin această rețea: transferul nu poate fi anulat.'),
'copy':('Скопировать адрес','Copy address','Copiază adresa'),
'copiedA':('Адрес скопирован','Address copied','Adresă copiată'),
'sel':('Адрес выделен, скопируйте его','Address selected, copy it','Adresa este selectată, copiați-o'),
'qrA':('QR-код этой страницы','QR code of this page','Codul QR al acestei pagini'),
'qrB':('QR-код адреса TRON','QR code of the TRON address','Codul QR al adresei TRON'),
'lang':('Язык','Language','Limbă'),
'intro':('Делаю программы, которые убирают мелкие неудобства: ищут скопированное, исправляют раскладку, сами проходят вход в гостиничный Wi-Fi.','I make apps that remove small annoyances: they find what you copied, fix text typed in the wrong keyboard layout and get through hotel Wi-Fi login pages.','Fac programe care elimină micile neplăceri: găsesc ce ați copiat, corectează textul scris cu tastatura greșită și trec singure de pagina de conectare Wi-Fi din hoteluri.'),
'site':('[Сайт-визитка]({U}) откроется и по QR-коду с картинки.','[My website]({U}) also opens from the QR code in the picture.','[Site-ul meu]({U}) se deschide și din codul QR din imagine.'),
'sqr':('QR-код адреса есть [на сайте]({S}).','The QR code of the address is [on the website]({S}).','Codul QR al adresei este [pe site]({S}).'),
'bug':('Нашли ошибку или не хватает функции? Напишите в разделе Issues нужного проекта.','Found a bug or missing a feature? Write in the Issues section of the project.','Ați găsit o eroare sau lipsește o funcție? Scrieți în secțiunea Issues a proiectului.'),
'clipcopilot':('Журнал буфера обмена по Win+V. Помнит 200 записей, ищет, исправляет раскладку и обменивается текстом с iPhone.','Clipboard history on Win+V. Keeps 200 items, searches them, fixes the keyboard layout and exchanges text with an iPhone.','Istoricul clipboardului la Win+V. Păstrează 200 de elemente, caută, corectează textul scris cu tastatura greșită și schimbă text cu iPhone-ul.'),
'textcopilot':('Исправляет выделенный текст и переводит с английского на русский и румынский по Ctrl+Shift+Y.','Corrects selected text and translates English into Russian and Romanian on Ctrl+Shift+Y.','Corectează textul selectat și traduce din engleză în rusă și română la Ctrl+Shift+Y.'),
'dmx-master':('Помощник светотехника в телефоне: раздаёт DMX-адреса и считает нагрузку по фазам. Работает без интернета.','A lighting technician’s helper on the phone: assigns DMX addresses and works out the load per phase. Works offline.','Ajutorul tehnicianului de lumini, pe telefon: atribuie adrese DMX și calculează sarcina pe faze. Funcționează fără internet.'),
'captive-auto':('Сам проходит страницу входа в Wi-Fi гостиниц и кафе. Только в тех сетях, которые вы разрешили.','Gets through hotel and cafe Wi-Fi login pages for you. Only on networks you have allowed.','Trece singur de pagina de conectare Wi-Fi din hoteluri și cafenele. Doar în rețelele permise de voi.'),
'nekodrop-bar':('Кот на панели WinRust: открывает nekodrop, отправляет файлы и включает AirDrop на пять минут.','A cat on the WinRust taskbar: opens nekodrop, sends files and turns AirDrop on for five minutes.','O pisică pe bara WinRust: deschide nekodrop, trimite fișiere și pornește AirDrop pentru cinci minute.'),
'k-dmx-master':('Сайт для телефона','Website for phones','Site pentru telefon'),
'k-captive-auto':('Консоль, Rust','Command line, Rust','Linie de comandă, Rust'),
}
T.update({
'winrust-clay':('Загрузчик, который ставит на WinRust 0.9 и Windows мои доработки и тёмную тему и возвращает всё как было.','An installer that puts my improvements and a dark theme on WinRust 0.9 and Windows, and takes them back.','Un program care instalează îmbunătățirile mele și o temă întunecată pe WinRust 0.9 și Windows, apoi le poate anula.'),
'k-winrust-clay':('Для WinRust 0.9','For WinRust 0.9','Pentru WinRust 0.9'),
'n-winrust-clay':('Глина','Clay','Argilă'),
'telegram-clay':('Тёмная тема для Telegram на компьютере в тех же цветах, что и тема WinRust.','A dark theme for Telegram on the desktop, in the same colours as the WinRust theme.','O temă întunecată pentru Telegram pe calculator, în aceleași culori ca tema WinRust.'),
'k-telegram-clay':('Тема Telegram Desktop','Telegram Desktop theme','Temă Telegram Desktop'),
'n-telegram-clay':('Глина TG','Clay TG','Argilă TG'),
'q1':('Чем занимается AgressiveRuiner?','What does AgressiveRuiner do?','Cu ce se ocupă AgressiveRuiner?'),
'q2':('Что уже можно попробовать?','What can I try?','Ce pot încerca?'),
'q3':('Как поддержать?','How can I help?','Cum pot ajuta?'),
'scan':('Наведите камеру, и этот сайт откроется в телефоне.','Point your camera here to open this site on your phone.','Îndreptați camera aici ca să deschideți site-ul pe telefon.'),
'about':T['intro'],
})
T.update({
'leveler':('Держит ровную громкость: тихое делает громче, громкое тише. Один файл, без драйвера и прав администратора.','Keeps the volume even: raises quiet sound and lowers loud sound. One file, no driver and no administrator rights.','Menține volumul constant: ridică sunetul slab și îl coboară pe cel puternic. Un singur fișier, fără driver și fără drepturi de administrator.'),
})
T.update({
'clay-panel':('Тёмная панель управления для Windows: поиск по всем настройкам, свои страницы для мыши, клавиатуры, электропитания и Проводника.','A dark control panel for Windows: search across all settings, its own pages for mouse, keyboard, power and File Explorer.','Un panou de control întunecat pentru Windows: căutare în toate setările, pagini proprii pentru mouse, tastatură, alimentare și Explorer.'),
})
T.update({
'sharkpult':('Управляет наушниками Razer BlackShark V3 Pro без Razer Synapse: баланс игры и чата, шумоподавление, эквалайзер, громкость каждой программы.','Controls the Razer BlackShark V3 Pro headset without Razer Synapse: game/chat balance, noise cancelling, equalizer, volume of every program.','Controlează căștile Razer BlackShark V3 Pro fără Razer Synapse: balans joc/chat, anularea zgomotului, egalizator, volumul fiecărui program.'),
})
