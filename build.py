"""Build the website into _site and check its links. Needs only Python 3.

All text is in this file; pictures, fonts and styles are in static/.
"""
import pathlib, re, shutil

CONTACT = 'kotomimi@davidstosik.me'
# Set to 'https://apps.apple.com/app/id6842404633' on release day. Until then the page says "coming soon".
APP_STORE = ''
SITE = 'https://kotomimi.davidstosik.me/'
UPDATED = {'en': 'December 22, 2026', 'fr': '22 décembre 2026', 'ja': '2026年12月22日'}
root = pathlib.Path(__file__).resolve().parent
site = root / '_site'
MAIL = f'<a href="mailto:{CONTACT}">{CONTACT}</a>'

# Home page text. Headlines match the App Store screenshots, which also supply the pictures.
HOME = {
 'en': dict(headline=('Little words,', 'big treasures'),
  soon='Coming soon to the App Store', store='Get it on the App Store', needs='For iPhone with iOS 17 or later.',
  hero_alt='The scrapbook on an iPhone: photos and quotes from Hana, age 5, held on with tape.',
  steps=[
   ('compose', 'Catch it before you forget', 'Tap, type, save. You can also touch and hold the app icon, or ask Siri to create a note in Kotomimi.', 'Writing “Slow down! The moon can’t keep up.”'),
   ('read', 'See their age on that day', 'Add a birthday and every quote shows how old your child was. Add a photo, a drawing or the story behind it.', 'One quote open full screen, with a drawing, the date and Hana’s age.'),
   ('timeline', 'Slide back to any day', 'Follow the timeline, peel back the tape and read one page at a time. Search finds the line you half remember.', 'The timeline moved back to October.')],
  keep='Yours to keep', keep_text='There is no account, advertising or tracking, and nothing you write is sent to us. Your scrapbook is stored on your iPhone, and you can save a complete copy, photos included, whenever you like.',
  policy='Read the privacy policy', name_note='“Kotomimi” joins the Japanese words for “word” and “ear.”'),
 'fr': dict(headline=('Petits mots,', 'grands trésors'),
  soon='Bientôt sur l’App Store', store='Télécharger sur l’App Store', needs='Pour iPhone avec iOS 17 ou une version ultérieure.',
  hero_alt='L’album sur un iPhone : des photos et des phrases de Hana, 5 ans, fixées avec du ruban adhésif.',
  steps=[
   ('compose', 'Notez-le vite, avant d’oublier', 'Touchez, écrivez, enregistrez. Vous pouvez aussi garder le doigt sur l’icône de l’app, ou demander à Siri de créer une note dans Kotomimi.', 'Saisie de la phrase « Ralentis ! La lune n’arrive pas à suivre. »'),
   ('read', 'Retrouvez leur âge ce jour-là', 'Ajoutez une date de naissance : chaque phrase affiche l’âge de votre enfant. Joignez une photo, un dessin ou l’histoire derrière les mots.', 'Une phrase en plein écran, avec un dessin, la date et l’âge de Hana.'),
   ('timeline', 'Remontez le temps', 'Suivez la frise, décollez le ruban adhésif et relisez votre album page après page. La recherche retrouve la phrase dont vous ne vous souvenez qu’à moitié.', 'La frise ramenée au mois d’octobre.')],
  keep='Vos souvenirs vous appartiennent', keep_text='Aucun compte, aucune publicité, aucun suivi : rien de ce que vous écrivez ne nous est envoyé. Votre album est enregistré sur votre iPhone, et vous pouvez en garder une copie complète, photos comprises, quand vous voulez.',
  policy='Lire la politique de confidentialité', name_note='« Kotomimi » réunit les mots japonais pour « parole » et « oreille ».'),
 'ja': dict(headline=('あの子のことばを、', 'たからものに'),
  soon='App Storeで近日公開', store='App Storeで入手', needs='iOS 17以降のiPhoneに対応。',
  hero_alt='iPhoneに表示したアルバム。5歳のはなのことばと写真が、テープで貼られている。',
  steps=[
   ('compose', '忘れないうちに、すぐ書ける', 'タップして、書いて、保存するだけ。アプリのアイコンを長押ししたり、Siriに「ことみみでメモを作成」と話しかけたりしても残せます。', '「ゆっくり！お月さまが追いつけないよ」と入力しているところ。'),
   ('read', 'そのときの年齢も、いっしょに', '誕生日を登録すると、ことばを言った日の年齢が表示されます。写真や絵、そのときのシチュエーションもそえられます。', 'ひとつのことばを全画面で表示。絵と日付、はなの年齢がそえられている。'),
   ('timeline', '日付をなぞって、あの日へ', '目盛りをなぞり、テープをはがして、1ページずつ読み返せます。うろ覚えのことばは、検索で見つかります。', '目盛りを10月まで戻したところ。')],
  keep='記録は、あなたのもの', keep_text='アカウント登録も、広告も、行動追跡もありません。書いた内容が開発者に送られることもありません。アルバムはiPhoneに保存され、写真も含めた全体をいつでも書き出せます。',
  policy='プライバシーポリシーを読む', name_note='「ことみみ」は、「ことば」と「みみ」から生まれた名前です。'),
}

PAGES = {
 'en': dict(name='Kotomimi', path='', help='Help', privacy='Privacy',
  tag='Keep the things kids say.', intro='A family scrapbook for iPhone. Write down your child’s exact words, with the date and how old they were.',
  faq='Questions', contact='Contact', contact_text=f'Something not working, or an idea to share? Write to {MAIL}. English, French and Japanese are all welcome. Please leave out anything private about your child.',
  questions=[
   ('Where are my quotes and photos stored?', 'On your iPhone, inside the app. Each iPhone has its own scrapbook, and nothing syncs between devices.'),
   ('How do I keep a backup?', 'Open Settings (the gear), choose Export library, then Prepare ZIP. Save the file somewhere you trust, such as iCloud Drive or a computer. Export again after adding new quotes.'),
   ('How do I move to a new iPhone?', 'Save the exported ZIP to Files. On the new iPhone, open Settings in Kotomimi, choose Import library and select the ZIP. Quotes already in the scrapbook are not duplicated.'),
   ('What happens if I delete the app?', 'Its scrapbook is deleted from that iPhone too. Export your library first.'),
   ('Can I delete one quote?', 'Yes. Open the quote, tap Edit, then Delete. You can also touch and hold it in the scrapbook.'),
   ('How do I use Siri?', 'Say “Siri, create a note in Kotomimi,” then say your child’s words.'),
   ('Which iPhones work?', 'Any iPhone with iOS 17 or later.')],
  title='Privacy policy', summary='Your scrapbook stays with you. We do not receive, see or sell what you write, your photos, or anything about your child.',
  sections=[
   ('Who we are', f'Kotomimi is made by David Stosik. For any privacy question, write to {MAIL}.'),
   ('What the app stores', 'Kotomimi stores what you enter: quotes, dates, context, photos, and children’s names, birth dates and drawing details. All of it is kept on your iPhone. There is no Kotomimi account or server, and the app contains no advertising, analytics or tracking.'),
   ('Photos and camera', 'The app receives only the photos you pick, through Apple’s photo picker. It asks for the camera only when you choose to take a picture. Saved copies have their location and other metadata removed.'),
   ('When information leaves the app', 'Only when you send it. You can share a quote, export your library as a ZIP file, or copy an illustration prompt and paste it elsewhere. The app or service you choose then handles that information under its own policy. A ZIP export contains your whole scrapbook, so choose its destination with care.'),
   ('Apple services', 'Siri and dictation are provided by Apple and follow your iPhone settings. If you back up your iPhone, Apple’s backup may include your scrapbook. If you share analytics with app developers in your iPhone settings, Apple may give us crash and usage statistics that do not include what you write.'),
   ('Children', 'Kotomimi is made for parents and is not directed at children. Any information about a child is entered by an adult and stays on that adult’s iPhone.'),
   ('Keeping and deleting', 'Your scrapbook stays until you remove it. You can delete a quote, photo or child’s profile at any time. Deleting the app deletes its scrapbook from that iPhone. Copies you exported, shared or backed up are yours to delete.'),
   ('If you write to us', 'We use your email address and message only to answer you, and we delete them on request.'),
   ('Test versions', 'Test versions distributed through TestFlight can include an optional tool for sending a report through a GitHub account. A report contains what you type in it and your app version, device type, iOS version and language. The App Store version does not include this tool.'),
   ('This website', 'This site uses no cookies or analytics. It is hosted by GitHub Pages, which may log visitors’ IP addresses for security.'),
   ('Changes', 'If this policy changes, the new version will appear here with a new date.')],
  updated='Last updated: '),
 'fr': dict(name='Kotomimi', path='fr/', help='Aide', privacy='Confidentialité',
  tag='Gardez les mots de vos enfants.', intro='Un album de famille pour iPhone. Notez les mots exacts de votre enfant, avec la date et son âge ce jour-là.',
  faq='Questions', contact='Contact', contact_text=f'Un problème, une idée ? Écrivez à {MAIL}, en français, en anglais ou en japonais. Merci de ne rien indiquer de privé sur votre enfant.',
  questions=[
   ('Où sont enregistrés mes souvenirs et mes photos ?', 'Sur votre iPhone, dans l’app. Chaque iPhone a son propre album, sans synchronisation entre appareils.'),
   ('Comment faire une sauvegarde ?', 'Ouvrez Réglages (la roue dentée), choisissez « Exporter la bibliothèque », puis préparez le fichier ZIP. Enregistrez-le dans un endroit de confiance, comme iCloud Drive ou un ordinateur. Refaites un export après avoir ajouté des souvenirs.'),
   ('Comment passer à un nouvel iPhone ?', 'Enregistrez le ZIP exporté dans Fichiers. Sur le nouvel iPhone, ouvrez Réglages dans Kotomimi, choisissez « Importer une bibliothèque » et sélectionnez le ZIP. Les souvenirs déjà présents ne sont pas ajoutés en double.'),
   ('Que se passe-t-il si je supprime l’app ?', 'Son album est aussi supprimé de cet iPhone. Exportez d’abord votre bibliothèque.'),
   ('Puis-je supprimer un seul souvenir ?', 'Oui. Ouvrez-le, touchez « Modifier », puis « Supprimer ». Vous pouvez aussi garder le doigt dessus dans l’album.'),
   ('Comment utiliser Siri ?', 'Dites « Siri, crée une note dans Kotomimi », puis dictez les mots de votre enfant.'),
   ('Quels iPhone sont compatibles ?', 'Tous les iPhone avec iOS 17 ou une version ultérieure.')],
  title='Politique de confidentialité', summary='Votre album reste chez vous. Nous ne recevons, ne voyons et ne vendons ni vos textes, ni vos photos, ni aucune information sur votre enfant.',
  sections=[
   ('Qui sommes-nous ?', f'Kotomimi est créée par David Stosik. Pour toute question sur la confidentialité, écrivez à {MAIL}.'),
   ('Ce que l’app enregistre', 'Kotomimi enregistre ce que vous saisissez : phrases, dates, contexte, photos, ainsi que les prénoms, dates de naissance et détails de dessin des enfants. Tout est conservé sur votre iPhone. Il n’existe ni compte ni serveur Kotomimi, et l’app ne contient ni publicité, ni mesure d’audience, ni suivi.'),
   ('Photos et appareil photo', 'L’app ne reçoit que les photos que vous choisissez dans le sélecteur d’Apple. Elle demande l’accès à l’appareil photo uniquement quand vous décidez de prendre une photo. La position et les autres métadonnées sont retirées des copies enregistrées.'),
   ('Quand des informations quittent l’app', 'Uniquement quand vous les envoyez. Vous pouvez partager une phrase, exporter votre bibliothèque dans un fichier ZIP, ou copier une consigne d’illustration pour la coller ailleurs. L’app ou le service choisi traite alors ces informations selon sa propre politique. L’export ZIP contient tout votre album : choisissez bien sa destination.'),
   ('Services d’Apple', 'Siri et la dictée sont fournis par Apple et suivent les réglages de votre iPhone. Si vous sauvegardez votre iPhone, la sauvegarde d’Apple peut inclure votre album. Si vous partagez les données d’analyse avec les développeurs dans les réglages de l’iPhone, Apple peut nous transmettre des statistiques d’utilisation et de plantage, qui ne contiennent pas ce que vous écrivez.'),
   ('Enfants', 'Kotomimi est destinée aux parents et ne s’adresse pas aux enfants. Les informations sur un enfant sont saisies par un adulte et restent sur l’iPhone de cet adulte.'),
   ('Conservation et suppression', 'Votre album est conservé jusqu’à ce que vous le supprimiez. Vous pouvez supprimer à tout moment une phrase, une photo ou le profil d’un enfant. Supprimer l’app supprime son album de cet iPhone. Il vous revient de supprimer les copies exportées, partagées ou sauvegardées.'),
   ('Si vous nous écrivez', 'Nous utilisons votre adresse e-mail et votre message uniquement pour vous répondre, et nous les supprimons sur demande.'),
   ('Versions de test', 'Les versions de test distribuées par TestFlight peuvent contenir un outil facultatif pour envoyer un rapport avec un compte GitHub. Un rapport contient ce que vous y écrivez, ainsi que la version de l’app, le type d’appareil, la version d’iOS et la langue. La version de l’App Store ne contient pas cet outil.'),
   ('Ce site', 'Ce site n’utilise ni cookies ni mesure d’audience. Il est hébergé par GitHub Pages, qui peut enregistrer l’adresse IP des visiteurs pour des raisons de sécurité.'),
   ('Modifications', 'Si cette politique change, la nouvelle version sera publiée ici avec une nouvelle date.')],
  updated='Dernière mise à jour : '),
 'ja': dict(name='ことみみ', path='ja/', help='ヘルプ', privacy='プライバシー',
  tag='あの子のことばを、たからものに。', intro='iPhoneのための、家族のアルバム。お子さんのことばをそのまま、日付とそのときの年齢といっしょに残せます。',
  faq='よくある質問', contact='お問い合わせ', contact_text=f'不具合やご意見は {MAIL} までお送りください。日本語、英語、フランス語で受け付けています。お子さんの個人的な情報は書かないようお願いします。',
  questions=[
   ('ことばや写真はどこに保存されますか？', 'お使いのiPhoneのアプリ内に保存されます。アルバムはiPhoneごとに分かれていて、端末間の同期はありません。'),
   ('バックアップの方法は？', '「設定」（歯車）を開き、「コレクションを書き出す」からZIPを準備します。iCloud Driveやパソコンなど、信頼できる場所に保存してください。新しいことばを追加したら、もう一度書き出してください。'),
   ('新しいiPhoneに移すには？', '書き出したZIPを「ファイル」に保存します。新しいiPhoneのことみみで「設定」を開き、「ライブラリを読み込む」からZIPを選びます。すでにあることばは重複しません。'),
   ('アプリを削除するとどうなりますか？', 'そのiPhoneのアルバムも削除されます。先にコレクションを書き出してください。'),
   ('ひとつだけ削除できますか？', 'はい。ことばを開いて「編集」、「削除」の順にタップします。アルバムで長押ししても削除できます。'),
   ('Siriの使い方は？', '「Siri、ことみみでメモを作成」と話しかけて、お子さんのことばを伝えます。'),
   ('対応しているiPhoneは？', 'iOS 17以降のiPhoneで使えます。')],
  title='プライバシーポリシー', summary='アルバムは、あなたの手元に。書いた内容も、写真も、お子さんの情報も、開発者が受け取ったり、見たり、販売したりすることはありません。',
  sections=[
   ('開発者', f'ことみみは、David Stosikが開発しています。プライバシーに関するお問い合わせは {MAIL} までお送りください。'),
   ('アプリが保存する情報', 'ことば、日時、シチュエーション、写真、お子さんの名前、誕生日、イラスト用の情報など、あなたが入力した内容を保存します。すべてお使いのiPhoneに保存されます。ことみみのアカウントやサーバーはなく、広告、アクセス解析、行動追跡もありません。'),
   ('写真とカメラ', 'アプリが受け取るのは、Appleの写真選択画面で選んだ写真だけです。カメラの使用許可は、写真を撮るときにだけ求めます。保存する写真からは、位置情報などのメタデータを取り除きます。'),
   ('情報がアプリの外に出るとき', 'あなたが送ったときだけです。ことばの共有、ZIPファイルへの書き出し、イラスト用の文章のコピーができます。送り先のアプリやサービスでは、それぞれのポリシーに従って情報が扱われます。ZIPにはアルバム全体が含まれるため、保存先は慎重に選んでください。'),
   ('Appleのサービス', 'Siriと音声入力はAppleが提供し、iPhoneの設定に従って動作します。iPhoneをバックアップしている場合、Appleのバックアップにアルバムが含まれることがあります。iPhoneの設定で開発者との解析データの共有をオンにしている場合、Appleからクラッシュや利用状況の統計を受け取ることがありますが、書いた内容は含まれません。'),
   ('お子さんの情報', 'ことみみは保護者のためのアプリで、子どもを対象としたものではありません。お子さんの情報は保護者が入力し、その保護者のiPhoneに保存されます。'),
   ('保存期間と削除', 'アルバムは、あなたが削除するまで保存されます。ことば、写真、お子さんのプロフィールはいつでも削除できます。アプリを削除すると、そのiPhoneのアルバムも削除されます。書き出し、共有、バックアップしたコピーは、ご自身で削除してください。'),
   ('お問い合わせいただいた場合', 'メールアドレスと内容は返信のためだけに使い、ご希望があれば削除します。'),
   ('テスト版', 'TestFlightで配布するテスト版には、GitHubアカウントで報告を送る任意の機能が含まれることがあります。報告には、入力した内容と、アプリのバージョン、端末の種類、iOSのバージョン、言語が含まれます。App Store版にこの機能はありません。'),
   ('このウェブサイト', 'このサイトは、Cookieもアクセス解析も使いません。GitHub Pagesで公開しているため、セキュリティの目的で訪問者のIPアドレスが記録されることがあります。'),
   ('変更', 'このポリシーを変更した場合は、新しい日付とともにこのページに掲載します。')],
  updated='最終更新日：'),
}

def nbsp(text):
    for mark in '?!;': text = text.replace(f' {mark}', f' {mark}')
    return text.replace(' :', ' :').replace('« ', '« ').replace(' »', ' »')

def phone(up, language, name, alt, dark=None):
    image = f'<img class="phone" src="{up}images/{language}-{name}.webp" width="640" height="1390" alt="{alt}">'
    if dark:
        image = f'<picture><source srcset="{up}images/{language}-{dark}.webp" media="(prefers-color-scheme:dark)">{image}</picture>'
    return image

def home(language, up):
    h, p = HOME[language], PAGES[language]
    store = f'<a class="store" href="{APP_STORE}">{h["store"]}</a>' if APP_STORE else f'<p class="store">{h["soon"]}</p>'
    first, second = h['headline']
    steps = ''.join(f'<section>{phone(up, language, name, alt)}<h2>{title}</h2><p>{text}</p></section>'
                    for name, title, text, alt in h['steps'])
    return (f'<main><div class="hero"><div><h1>{first}<br><span>{second}</span></h1><p class="lead">{p["intro"]}</p>{store}'
            f'<p class="needs">{h["needs"]}</p></div>{phone(up, language, "scrapbook", h["hero_alt"], "dark")}</div>'
            f'<div class="steps">{steps}</div>'
            f'<section class="page keep"><h2>{h["keep"]}</h2><p>{h["keep_text"]}</p>'
            f'<p><a href="privacy/">{h["policy"]}</a></p><p>{h["name_note"]}</p></section></main>')

def write(language, kind):
    p = PAGES[language]
    suffix = f'{kind}/' if kind else ''
    path = p['path'] + suffix
    up = '../' * path.count('/') or './'
    if kind == 'privacy':
        title, blurb = p['title'], p['summary']
        body = f'<h1>{title}</h1><p class="lead">{blurb}</p>' + ''.join(f'<h2>{a}</h2><p>{b}</p>' for a, b in p['sections'])
        body += f'<p class="date">{p["updated"]}{UPDATED[language]}</p>'
    elif kind == 'help':
        title, blurb = p['help'], p['intro']
        body = f'<h1>{title}</h1><h2 id="contact">{p["contact"]}</h2><p>{p["contact_text"]}</p><h2>{p["faq"]}</h2>'
        body += ''.join(f'<h3>{a}</h3><p>{b}</p>' for a, b in p['questions'])
    else:
        title, blurb = p['tag'].rstrip('.。'), p['intro']
    main = f'<main class="page">{body}</main>' if kind else home(language, up)
    names = (('en', 'English'), ('fr', 'Français'), ('ja', '日本語'))
    others = ''.join(f'<a href="{up}{PAGES[l]["path"]}{suffix}" lang="{l}" hreflang="{l}">{n}</a>' for l, n in names if l != language)
    alternates = ''.join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PAGES[l]["path"]}{suffix}">\n' for l, _ in names)
    html = f'''<!doctype html>
<html lang="{language}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p['name']} · {title}</title>
<meta name="description" content="{blurb}">
<meta property="og:title" content="{p['name']} · {title}">
<meta property="og:description" content="{blurb}">
<meta property="og:image" content="{SITE}icon.png">
{alternates}<link rel="icon" href="{up}icon.png">
<link rel="stylesheet" href="{up}style.css">
<div class="wrap{'' if kind else ' wide'}">
<header><a class="brand" href="{up}{p['path']}"><img src="{up}icon.png" alt="">{p['name']}</a>
<nav><a href="{up}{p['path']}help/">{p['help']}</a><a href="{up}{p['path']}privacy/">{p['privacy']}</a>{others}</nav></header>
{main}
<footer>© 2026 David Stosik <a href="{up}{p['path']}help/#contact">{p['contact']}</a></footer>
</div>
</html>
'''
    target = site / path / 'index.html'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(nbsp(html) if language == 'fr' else html)

def check_links():
    """Stop the build, and so the deployment, when a page points to a missing file or section."""
    for page in site.rglob('*.html'):
        for link in re.findall(r'(?:href|src|srcset)="([^"]+)"', page.read_text()):
            if link.startswith(SITE):
                target = site / link.removeprefix(SITE)
            elif re.match(r'[a-z]+:', link):
                continue
            else:
                target = page.parent / link.split('#')[0]
            if target.is_dir():
                target /= 'index.html'
            section = link.partition('#')[2]
            if not target.is_file() or (section and f'id="{section}"' not in target.read_text()):
                raise SystemExit(f'{page.relative_to(site)}: broken link {link}')

shutil.rmtree(site, ignore_errors=True)
shutil.copytree(root / 'static', site)
for language in PAGES:
    for kind in ('', 'help', 'privacy'):
        write(language, kind)
check_links()
