---
title: パートナー向けData Locker
metadata:
  keywords:
    - Agencies
    - Ad Networks
    - Partners
    - Data Locker
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-rona-einat
    - Data Locker
    - Agencies
    - Ad Networks
  created_at: '2021-05-28T15:37:04Z'
  edited_at: '2026-11-12T12:01:49Z'
  id: 360020818517
  locale: ja
  section: Data Locker
  section_id: 6551591547409
  url: https://support.appsflyer.com/hc/ja/articles/360020818517
---
> **概要：** パートナー向けData Lockerは、アプリのデータを、パートナー（アドネットワークや代理店）が所有するAWS、GCS、BigQueryのストレージに配信します。

<Image align="center" alt="6133DataLockerForPartners.png" src="https://files.readme.io/f6cad12250fe07cf2b0a12b64eeaa597c83527b4b4e09aea11cc2a52ab53339b-4637680455313.png" />

<div id="data-locker-for-partners" />

## パートナー向けData Locker

パートナー向けData Lockerは、アプリのデータをクラウドストレージに配信します。広告主が権限を設定することで、AppsFlyerから対象のパートナーに、指定したデータを共有できるようになります。

<div id="data-locker-features" />

<Accordion title="Data Lockerの機能">

| 機能 | 説明 |
| --- | --- |
| 保存先の選択肢（クラウド） | 以下のサービスでパートナー自身が所有するストレージ（バケット）：<ul><li>AWS</li><li>GCS</li><li>Yandex</li><li>BigQuery</li></ul><Anchor target="_blank" href="/marketers/ja/docs/data-locker-for-marketers#storage-options">保存先の詳細</Anchor> |
| 複数アプリへの対応 | パートナーと連携しているアプリのデータに対応しています。データを受け取るには、広告主からレポートごとに権限を付与してもらう必要があります。 |
| データ形式の選択肢 | <ul><li>クラウドストレージのバケットの場合：<ul><li>CSV</li><li>Parquet</li><li>Adobe</li></ul></li><li>データウェアハウス</li></ul> |
| 更新頻度 | 更新頻度はレポートの種類によって異なります。<ul><li>**毎時：** 継続的に生成されるデータ</li><li>**日次：** 一部のレポートは1日単位で作成され、翌日に利用可能になります。</li></ul> |

</Accordion>

<div id="reports-available-for-partners" />

<Accordion title="パートナーが利用できるレポート">

利用できるレポートと、取得に必要な権限は、パートナーの種類によって異なります。ただし、Data Lockerの仕組み、保存先の選択肢、必要な設定は、パートナーの種類にかかわらず共通です。パートナーの種類に応じて、以下の記事を参照してください。

* <Anchor target="_blank" href="/partners/ja/docs/data-locker-reports-available-for-ad-networks">アドネットワーク</Anchor>
* <Anchor target="_blank" href="/partners/ja/docs/data-locker-reports-for-agencies">代理店</Anchor>
* <Anchor target="_blank" href="/partners/ja/docs/data-locker-reports-for-api-partners">マーケティングパートナー</Anchor>

</Accordion>

<div id="data-storage-architecture" />

## データの保存構成

<div id="overview" />

<Accordion title="概要">

データは、選択した保存先に書き込まれます。保存先はいつでも切り替えられます。変更は数時間以内に反映されます。

クラウドストレージのバケット内では、レポートの種類、日付、時刻に応じた階層構造のフォルダにデータが保存されます。以下の図は、この構造の例です。

<Image align="center" alt="DLFolderOVerview.png" src="https://files.readme.io/78f360ec1df72253e5b2cd725f3eecf4e17548a7f06b544a94a75a2c319d77a0-18107910420369.png" />

各レポートのデータは、そのレポートの時間別フォルダ（hフォルダ）に保存されます。

* 時間別フォルダの数は、レポートの配信頻度が毎時か日次かによって異なります。
* データはParquetまたはCSV形式で提供され、圧縮方式はSnappy、GZIP、非圧縮のいずれかです。
* データファイルは、複数の列（フィールド）で構成されています。
* 列の構成は、レポートの種類ごとに定義されています。

</Accordion>

<div id="folder-structure" />

<Accordion title="フォルダ構成">

| フォルダ | 説明 |
| --- | --- |
| data-locker-hourly | ![DLHourly.png](https://files.readme.io/c257b82d22622d97808a6c23603ac4eee9f2ab091bcb68a33637ac4fb749fdff-18107874510353.png)<ul><li>バケットの最上位フォルダは、ストレージサービスによって異なります。</li><li>*data-locker-hourly*フォルダには、レポートのトピックごとのフォルダが含まれます。</li></ul>**バケットの所有者とクラウドサービスに応じたフォルダ構成の例**：<ul><li>**パートナー所有のAWSバケット**：*&lt;af-datalocker-your bucket prefix>/&lt;generated-home-folder>&lt;subscription-id>*</li><li>**パートナー所有のGCSバケット：** &lt;your bucket name>/&lt;generated-home-folder>/&lt;subscription-id></li></ul> |
| t（トピック） | レポートの内容に応じた種類を表します。 |
| dt（日付） | 対象データの日付です。通常は、イベントが発生した日を表します。 |
| h（時刻） | hフォルダは、AppsFlyerがデータを受信した時間帯に対応しています。たとえば、14:00～15:00（UTC）に受信したインストールイベントは、h=14のファイルに配信されます。注意：データがAppsFlyerに届いてから、対応するhフォルダがData Lockerに配信されるまでには、約6時間の遅延があります。たとえば、h=14フォルダは、その6時間後の23:00（UTC）に配信されます。<br /><br />**フォルダの特徴**：<ul><li>hフォルダは、0～23の番号が付いた24個のフォルダで構成されます。例：h=0、h=1など。</li><li>これに加えて、前日分のイベントが日付をまたいで到着した場合（翌日の00:00～02:00 UTCに到着した場合）は、lateフォルダに保存されます。たとえば、月曜日の08:00にアプリがインストールされ、そのイベントが火曜日の01:00に届いた場合、月曜日のlateフォルダに記録されます。</li><li>02:00以降に到着したデータは、実際に到着した日時のフォルダに記録されます。</li><li>データを取り込む際は、lateフォルダのデータも必ず使用してください。このデータは、ほかのフォルダには含まれていません。</li><li>\_temporaryフォルダ：hフォルダ内に、一時フォルダが生成される場合があります。一時フォルダとそのサブフォルダは、処理の対象から除外してください。例：/t=impressions/dt=2021-04-11/h=18/**\_temporary**。</li></ul> |
| 全アプリをまとめたデータ | すべてのアプリのデータが、共通のデータファイルにまとめて提供されます。取り込み時は、各行のapp\_idフィールドでアプリを識別してください。<br /><br /><strong>h=2フォルダ内のデータファイルの例</strong><br /><br />![UnifiedByApp.png](https://files.readme.io/dbc39c2ce99c1ff607fd553b9c9034e55728c102f31fd18a501cc00910267b28-18107874522513.png)<ul><li>データを取り込む際は、以下を確認してください。<ul><li>\_SUCCESSフラグが設定されてから、データの処理を開始してください。</li><li>拡張子が<em>.gz</em>のファイルをすべて取り込んでください。</li></ul></li></ul> |
| 完了フラグ | 対象のhフォルダへの書き込みが最後のデータファイルまで完了すると、完了フラグが設定されます。<ul><li>\_SUCCESSフラグの存在を確認するまでは、フォルダ内のデータを読み込まないでください。</li><li>フォルダにデータが書き込まれない場合でも、\_SUCCESSフラグは設定されます。つまり、空のフォルダにも設定されます。</li></ul> |
| 圧縮 | ファイルはgz形式で圧縮されます。展開後のファイルには、以下の特徴があります。<ul><li>拡張子は付きません。</li><li>各ファイルのヘッダー行には、列名（フィールド名）が含まれます。</li></ul> |
| 列の順序 | レポート内のフィールドの順序は常に一定です。新しいフィールドは、既存のフィールドの右側に追加されます。<br /><br />列（フィールド）の定義は、レポートごとに決まっています。詳細は、該当するレポートの記事を参照してください。 |
| フィールドの値に関する注意事項 | **空欄のフィールド**：フィールドによっては、値が*null*になっているか、空欄になっている場合があります。これは、そのレポートでは出力するデータがないことを意味します。通常、*null*は、対象のレポートやアプリの種類では、そのフィールドに値が入らないことを示します。空文字列「""」は、そのフィールドは適用対象であるものの、入力するデータが見つからなかったことを示します。<br /><br />**タイムゾーンと通貨**：<br /><br />Data Lockerで提供されるデータには、アプリごとのタイムゾーンと通貨の設定は適用されません。以下の設定が適用されます。<ul><li>**タイムゾーン**：日付と時刻はUTCです。</li><li>**通貨**：event\_revenue\_usdフィールドの値は米ドルです。</li></ul>**カンマを含む値**：`` `"iPhone6,1"` ``のように、値全体がダブルクォーテーション（`"`）で囲まれます。 |

</Accordion>

<div id="data-files" />

<Accordion title="データファイル">

データファイルの構成は、データの分割方法によって異なります。

<table><thead><tr><th>内容</th><th colspan="2">詳細</th></tr></thead><tbody><tr><td>完了フラグ</td><td colspan="2"><p>対象のhフォルダへの書き込みが最後のデータファイルまで完了すると、完了フラグが設定されます。 </p><ul><li><p>_SUCCESSフラグの存在を確認するまでは、フォルダ内のデータを読み込まないでください。</p></li><li><p>対象のフォルダに書き込むデータがなく、フォルダが空の場合でも、_SUCCESSフラグは設定されます。 </p></li><li>注意：アプリごとにデータを分割する設定では、フラグは各アプリのフォルダではなく、hフォルダに設定されます。前のセクションの図を参照してください。 </li></ul></td></tr><tr><td>ファイルの種類</td><td colspan="2"><ul><li>データはParquetまたはCSV形式で提供され、圧縮方式はSnappy、GZIP、非圧縮のいずれかです。</li><li>展開後のデータファイルは、設定に応じてParquetまたはCSV形式になります。</li></ul></td></tr><tr><td>列の順序（CSVファイル） </td><td colspan="2"><p>CSVファイルでは、レポート内のフィールドの順序は常に一定です。新しいフィールドは、既存のフィールドの右側に追加されます。 </p><p>列の構成については、以下の点も確認してください。 </p><ul><li>ユーザージャーニーレポートの列構成は共通です。そのため、異なる種類のレポートでも、同様の手順でデータを取り込めます。レポートに含めるフィールドは選択できます。 各フィールドの意味は、<a href="/marketers/ja/docs/raw-data-field-dictionary" target="_blank">ローデータのフィールド定義</a>を参照してください。 </li><li>利用可能なレポートの一覧で「FF」と記載されているレポートは、この共通の列構成には従いません。 </li></ul></td></tr><tr><td>フィールドの値に関する注意事項</td><td colspan="2"><p><strong>空欄のフィールド：</strong>フィールドによっては、値が<em>null</em>になっているか、空欄になっている場合があります。これは、そのレポートでは出力するデータがないことを意味します。通常、<em>null</em>は、対象のレポートやアプリの種類では、そのフィールドに値が入らないことを示します。空文字列「""」は、そのフィールドは適用対象であるものの、入力するデータが見つからなかったことを示します。 </p><p>データの共有に制限がある媒体の場合、制限対象のフィールドの値はnullになります。 </p><p>基本的には、nullも空欄も、利用できるデータがない状態として扱ってください。 </p><p><strong>タイムゾーンと通貨</strong></p><p>アプリごとのタイムゾーンと通貨の設定は、Data Lockerに書き込まれるデータには影響しません。以下の設定が適用されます。 </p><ul><li> <strong>タイムゾーン</strong>：日付と時刻はUTCです。</li><li> <strong>通貨</strong>：event_revenue_usdフィールドの値は米ドルです。</li></ul><p><strong>カンマを含む値</strong>：<code>`"iPhone6,1"`</code>のように、値全体がダブルクォーテーション（`"`）で囲まれます。</p></td></tr></tbody></table>

</Accordion>

<div id="storage-options" />

<Accordion title="保存先の選択肢">

* データは、AWS、GCS、BigQueryのうち、選択した保存先に書き込まれます。
* 保存先はいつでも変更できます。
* 保存先を変更すると、以下のように処理されます。
  * 1時間以内に、新しい保存先へのデータの書き込みが開始されます。
  * 変更前の保存先にも、7日間の移行期間中は引き続きデータが書き込まれます。移行期間の終了日時は、管理画面に表示されます。移行期間中に、データの取り込み処理を更新してください。
  * **バケットの変更**：保存先を変更すると、7日間の移行期間中は両方の保存先にデータが送信されるため、その間にデータの取り込み処理を調整できます。

|  | パートナー所有のストレージ（GCS、AWS、BigQuery） |
| --- | --- |
| バケット名 | <ul><li>GCS：制限なし</li><li>AWS：パートナー自身で設定します。接頭辞としてaf-が必要です。</li></ul>例：`af-datalocker-your-bucket-name` |
| ストレージの所有者 | パートナー |
| ストレージのプラットフォーム | AWS, GCS, Yandex, BigQuery |
| パートナーがデータにアクセスするための認証情報 | AppsFlyerでは、この認証情報を把握していません。ストレージサービスから提供された認証情報を使用してください。 |
| データの保存期間 | パートナー自身で管理します。 |
| セキュリティ | ストレージはパートナー自身で管理します。<ul><li>**AWS**：AppsFlyerには、バケットに対するGetObject、ListBucket、DeleteObject、PutObjectの権限が必要です。バケットはAppsFlyer専用にしてください。ほかの用途には使用しないでください。</li><li><Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#gcs-storage">GCS</Anchor></li></ul> |

<div id="notice-to-security-officers" />

#### **セキュリティ担当者への注意事項**

以下の点を確認してください。

* バケットまたは保存先は、AppsFlyer専用にしてください。 AppsFlyer以外から、バケットにデータが書き込まれないようにしてください。
* AppsFlyerがデータを書き込んでから25時間が経過した後は、バケット内のデータを削除できます。
* 保存先に書き込まれるデータは、AppsFlyerのサーバーにあるデータのコピーです。 AppsFlyerのサーバーでは、当社の保存ポリシーに従ってデータが引き続き保持されます。
* 技術的な理由により、データを削除してから書き込み直す必要が生じる場合があります。そのため、削除権限と一覧取得権限が必要です。一覧取得権限も削除権限も、パートナーにとってセキュリティ上のリスクとなるものではありません。一覧取得については、バケットに書き込みを行うのがAppsFlyerだけであるためです。削除については、データを再生成できるためです。

</Accordion>

<div id="multipleconnection-principles-more-than-one-destination" />

<Accordion title="複数の接続先を使用する場合">

Data Lockerでは、データの一部またはすべてを、接続設定で指定した複数の保存先に送信できます。たとえば、アプリAのデータをAWSに、アプリBのデータをGCSに送信できます。

各接続には、保存先を含むData Lockerの設定一式が含まれます。それぞれの接続設定は独立しています。

接続を管理する際は、以下の点を確認してください。

* Data Lockerの設定では、接続はタブで表示されます。接続ごとに専用の設定タブがあり、そのタブから接続を管理できます。デフォルトのタブ名は「Data Locker」です。
* 新しい接続を作成するには、以下の手順を実行します。
  1. <strong>［接続を追加］</strong>をクリックします。
  2. 接続名を入力し、ストレージの種類を選択します。
  3. <strong>［保存］</strong>をクリックします。  
     保存すると、デフォルトの「Data Locker」タブの横に、新しい接続が表示されます。各タブのアイコンは、ストレージの種類を表します。
* 接続の詳細表示、複製、削除を行うには、［⋮（オプション）］をクリックします。

</Accordion>

<div id="procedures" />

## 設定手順

<div id="set-up-data-locker" />

<Accordion title="Data Lockerの設定">

以下の手順でData Lockerを設定します。設定の変更は3時間以内に反映されます。

**事前準備：**

以下のうち、使用する保存先の設定を1つ以上完了してください。

* <Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#aws-storage">AWS</Anchor>バケット
* <Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#gcs-storage">GCS</Anchor>バケット
* ［Beta機能］<Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#yandex">Yandex</Anchor>バケット
* <Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#bigquery">BigQuery</Anchor>データウェアハウス

**![AppsFlyerAdmin_us-en.png](https://files.readme.io/d67fdedd94c56e8da776e590b12883503f47d36f0d58b996c4c64cc5d0e9c675-16281491712785.png) Data Lockerを設定するには、以下の手順を実行します。**

1. <Anchor target="_blank" href="https://hq1.appsflyer.com/auth/login">AppsFlyerのパートナー管理画面</Anchor>にログインします。
2. 次の場所に移動します。
   * **広告主**：AppsFlyerのサイドバーで、**［エクスポート］** > <strong>［Data Locker］</strong>を開きます。
   * **マーケティングパートナー**：**アカウントメニュー** > <strong>［Data Locker］</strong>をクリックします。
3. <Anchor target="_blank" href="/marketers/ja/docs/data-locker-for-marketers?query=data%20locker%20for#set-up-data-locker">Data Lockerの設定手順</Anchor>のステップ3～16を実行します。

</Accordion>

<div id="additional-information" />

## 補足情報

<div id="traits-and-limitations" />

<Accordion title="仕様と制限事項">

| **項目** | 説明 |
| --- | --- |
| アプリごとのタイムゾーン | 対象外 |
| アプリごとの通貨 | 非対応 |
| サイズの制限 | 対象外 |
| 更新頻度 | データは、本記事で説明している各レポートの更新頻度に従って更新されます。 |
| 過去のデータ | 非対応 |
| チームメンバーのアクセス | チームメンバーはData Lockerを設定できません。 |

</Accordion>

<div id="troubleshooting" />

<Accordion title="トラブルシューティング">

<Anchor target="_blank" href="/marketers/ja/docs/data-locker-for-marketers#troubleshooting">トラブルシューティングガイド</Anchor>を参照してください。

</Accordion>

<div data-zendesk-anchors="data-locker-for-partners=%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91data-locker h_01H8Y0DGS4Y2N99YNYEEJA6RSF=%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91data-locker h_01H8Y0DGS4EM06PYNS1DRMZM6Y=data-locker-features h_01H8Y0DGS4A0MYGVZ9XQ49EBT2=reports-available-for-partners data-storage-architecture=%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E4%BF%9D%E5%AD%98%E6%A7%8B%E6%88%90 h_01H8Y0DGS4WTAJV7QE2DX3VGBP=%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E4%BF%9D%E5%AD%98%E6%A7%8B%E6%88%90 h_01H8Y0DGS4BQHBKNHZ4CD9ZMT4=overview h_01H8Y0DGS43JAREX23YX1F125K=folder-structure h_01H8Y0DGS524WNXY63351XGJKA=data-files h_01H8Y0DGS5MV6J1MMJJS8G4HC4=storage-options notice-to-security-officers=%E3%82%BB%E3%82%AD%E3%83%A5%E3%83%AA%E3%83%86%E3%82%A3%E6%8B%85%E5%BD%93%E8%80%85%E3%81%B8%E3%81%AE%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A0%85 h_01H8Y0DGS5R4QX01WBK2S33QP5=%E3%82%BB%E3%82%AD%E3%83%A5%E3%83%AA%E3%83%86%E3%82%A3%E6%8B%85%E5%BD%93%E8%80%85%E3%81%B8%E3%81%AE%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A0%85 h_01H8Y0DGS56GN6TVTSEV713DWQ=multipleconnection-principles-more-than-one-destination procedures=%E8%A8%AD%E5%AE%9A%E6%89%8B%E9%A0%86 h_01H8Y0DGS5588GQPZT7MQ686T3=%E8%A8%AD%E5%AE%9A%E6%89%8B%E9%A0%86 h_01H8Y0DGS57YK2PZ9ENZ80EWRJ=set-up-data-locker additional-information=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1 h_01H8Y0DGS5SYZRWFAXDSKE3YHX=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1 h_01H8Y0DGS540HK8MSCFYT9Q1RM=traits-and-limitations h_01H8Y0DGS55PJ7HV1PQ72XDDAB=troubleshooting" />
