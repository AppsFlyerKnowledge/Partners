---
title: アドネットワーク向けユーザー管理
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Marketers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Marketers
    - Mobile Attribution
    - Ad Networks
  created_at: '2021-12-19T11:16:28Z'
  edited_at: '2026-11-12T12:07:18Z'
  id: 4414238502289
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/4414238502289
---
> **概要：** アドネットワークアカウントのAppsFlyerユーザーを作成・管理し、利用できる機能を定めるロールを割り当てます。

<div id="background" />

## 基本情報

AppsFlyerのアドネットワークアカウントには、複数のユーザーを登録できます。各ユーザーに割り当てるロールによって、利用できる機能が決まります。

<strong>Admin（管理者）</strong>ロールは、すべての機能を利用できます。 <strong>Marketing（マーケティング）</strong>ロールが利用できる機能は、管理者よりも限られています。ロールごとに利用できる機能の一覧は、<strong>［User management（ユーザー管理）］</strong>画面の[［Roles（ロール）］タブ](/docs/user-management-for-ad-networks#rolesロールタブ)で確認できます。

<div id="more-about-roles" />

## ロールについて

原則として、すべてのロールはあらかじめ定義されています。ロールごとに利用できる機能は固定されており、機能を個別に組み合わせることはできません。ただし、ユーザーのロールを変更すれば、利用できる機能をいつでも変更できます。後述の[アカウント所有者](/docs/user-management-for-ad-networks#特別な権限を持つadminロール)は例外です。

<div id="example" />

> 📄 **例**
>
> Bill Batesに<strong>Marketing（マーケティング）</strong>ロールを割り当てたとします。このロールでは、Billは<strong>Validation Rules（検証ルール）</strong>を管理できますが、<strong>Audit log（監査ログ）</strong>にはアクセスできません。
>
> **質問：** BillをMarketingロールのまま、監査ログにもアクセスできるようにできますか？検証ルールを管理する権限を外すことはできますか？
>
> **回答：** できません。 BillがMarketingロールである限り、監査ログへのアクセス権限を追加することはできません。同様に、検証ルールを管理する権限を外すこともできません。別のロールを割り当てれば、利用できる機能は、そのロールに定められたものに変わります。

<div id="temp-rolesan-exception-to-the-rule" />

### 移行用ロール（Temp role）という例外

以前のユーザー管理システムを利用していたAppsFlyerアカウントでは、全ユーザーが権限を変更せずに新システムに移行されました。旧システムで選べたアカウントの種類は、AdminとTeam memberのみでした。そのため、これらのユーザーの多くには、現在のシステムで<strong>移行用ロール（Temp role）</strong>が割り当てられています。

詳しくは、[移行用ロールの管理](/docs/user-management-for-ad-networks#managing-temp-roles)を参照してください。

<div id="admina-special-role" />

### 特別な権限を持つAdminロール

AppsFlyerアカウントには、**1人以上**の管理者が必要です。複数の管理者を設定することもできます。 Adminロールには、以下の特性があります。

* Adminロールは、以下を含むアカウントの**すべて**の機能・データにアクセスできます。

  * すべての機能
  * 現在登録されているすべてのアプリと、今後追加されるすべてのアプリ
  * すべてのメディアソースと地域

  Adminロールに付与される全面的なアクセス権限は、変更・制限できません。
* <span id="account-owner"></span>**アカウント所有者：** アカウント開設時に作成されたユーザーには、デフォルトでAdminロールが割り当てられます。
  * アカウント所有者は、[ユーザー管理](/docs/user-management-for-ad-networks#ユーザー管理画面)画面から削除したり、Adminロールを解除したり、その他の編集を行ったりすることはできません。アカウント所有者のメールアドレスも変更できません。
    * アカウント所有者を変更する必要がある場合は、[後述の手順](/docs/user-management-for-ad-networks#changing-the-account-owner)に従ってください。
  * アカウント開設当初は、ユーザー管理権限を持つ別のユーザーを作成するまで、アカウント所有者がユーザーの追加を行います。
* 管理者は、<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">APIトークンとS2Sトークンを管理</Anchor>できます。
* アカウント所有者以外の管理者は、ユーザー管理画面から別のロールに変更したり、AppsFlyerアカウントから削除したり**できます**。

<div id="user-management-page" />

## ユーザー管理画面

**ユーザー管理画面にアクセスするには：**

1. 上部メニューバーで、メールアドレスのドロップダウンメニューをクリックします。
2. <strong>［User management（ユーザー管理）］</strong>を選択します。

<div id="users-tab" />

### ［Users（ユーザー）］タブ

<strong>［Users（ユーザー）］</strong>タブには、アカウント内の全ユーザーが表形式で表示されます。このタブから、ユーザーの作成・管理・削除を行います。

* <strong>［User（ユーザー）］</strong>列の見出しをクリックすると、アルファベットの昇順・降順で並べ替えられます。
* 検索ボックスで特定のユーザーを検索して表示できます。
* フィルターアイコンをクリックします。 <Image alt="filter_icon.png" src="https://files.readme.io/1ceaac3efead3a218909988be1d50a2f0af93b07360f7197cd398b11d661992b-16162502598417.png" width="25px" /> <strong>［Role（ロール）］</strong>列の見出しにあるこのアイコンで、ユーザーをロール別に絞り込めます。移行用ロールも対象です。
  * 絞り込みを解除するには、フィルターのドロップダウンリストで<strong>［None（なし）］</strong>を選択します。
* チェックボックスを使って、[複数のユーザーを同時に編集](/docs/user-management-for-ad-networks#複数ユーザーの一括編集)することもできます。

<div id="roles-tab" />

### ［Roles（ロール）］タブ

<strong>［Roles（ロール）］</strong>タブには、以下を含む、アカウント内で定義された全ロールが表示されます。

* Admin、Marketing、Team managerの3つの[定義済みロール](/docs/user-management-for-ad-networks#ロールについて)
* 現在ユーザーに割り当てられている[移行用ロール](/docs/user-management-for-ad-networks#移行用ロールtemp-roleという例外)

左側のパネルでロール名をクリックすると、以下を確認できます。

* そのロールで利用できる機能の詳細
* そのロールが現在割り当てられているユーザー数（画面右上に表示）
  * ユーザーアイコン<Image alt="user_icon.png" src="https://files.readme.io/afd47a11e82e0cfac3240fe39582bd141639465952f6eef76bcf1f6e7532d6a9-16162513473937.png" width="21px" />にカーソルを合わせると、先頭の20人の一覧が表示されます。

<div id="creating-a-user" />

## ユーザーの作成

**新しいユーザーを作成するには：**

1. <strong>［Users（ユーザー）］</strong>タブで、<strong>［New user（新規ユーザー）］</strong>ボタンをクリックします。
2. ユーザーの名前を入力します（必須）。
   * 文字、数字、スペース、ピリオド（.）、ハイフン（-）、アンダースコア（\_）、一重引用符（'）、二重引用符（"）を使用できます。
   * その他の特殊文字は使用できません。
3. ユーザーのメールアドレスを入力します（必須）。

   * 文字、数字、アポストロフィ（'）、アンパサンド（&）、ドル記号（$）、ハッシュ記号（#）、ハイフン（-）、アンダースコア（\_）、ピリオド（.）を使用できます。
   * 連続する2つのピリオド（..）や、その他の特殊文字は使用できません。
   * 末尾は有効なメールドメインである必要があります。

   <div id="important" />

   > 🚧 **重要！**
   >
   > AppsFlyerでは、ユーザーの識別にメールアドレスを使用します。そのため、以下の点にご注意ください。
   >
   > * メールアドレスを変更するには、ユーザーを削除して作成し直す必要があります。
   > * 実際にメールを受信できる、有効なメールアドレスが必要です。
   > * いずれのAppsFlyerアカウントでも、ほかのユーザーに使用されていないメールアドレスである必要があります。
   >   * 同じアカウントまたは別のアカウントですでに使用されているメールアドレスを入力すると、*「Can't create this user（このユーザーを作成できません）」*と表示されます。 [後述のトラブルシューティング](/docs/user-management-for-ad-networks#troubleshooting-can-t-create-this-user)の手順に従って対処してください。

4. ユーザーの部署を選択します（任意）。
5. ユーザーのロールを選択します（必須）。
6. ユーザーがアクセスできるアプリを選択します。
   1. デフォルトでは、アカウントに現在登録されているすべてのアプリと、今後追加されるすべてのアプリにアクセスできます。変更する場合は、チェックボックスでアプリを選択・解除します。
   2. 今後追加されるすべてのアプリへのアクセスを許可できるのは、現在登録されているすべてのアプリにアクセスできるユーザーのみです。
7. <strong>［Save（保存）］</strong>をクリックして、ユーザーを作成します。
8. **ユーザー側での操作：** 有効なユーザー（チームメンバー）になるには、受信した招待メールから[アカウントを有効化](#ユーザーアカウントの有効化)する必要があります。

<div id="becoming-an-active-user" />

#### ユーザーアカウントの有効化

前述の[ユーザーの作成](/docs/user-management-for-ad-networks#ユーザーの作成)を完了して<strong>［Save（保存）］</strong>をクリックすると、アカウント有効化の招待メールがユーザーに届きます。有効化リンクの有効期間は48時間です。招待メールが届かない場合や、リンクの有効期限が切れた場合は、[招待を再送信](/docs/user-management-for-ad-networks#resending-a-user-invitation)できます。

ユーザー管理画面では、新しいユーザーの名前の近くに封筒アイコン![pending_invitation_icon.png](https://files.readme.io/68ac08ab6e52191a592350f82996f7ade9d181773d0bdbc6e2cb60315b60a8f2-16162502609553.png)が表示されます。これは、招待を送信済みで、アカウントの有効化を待っていることを示します。ユーザーがアカウントを有効化すると、封筒アイコンは消えます。

<div id="editing-users" />

## ユーザーの編集

ユーザーは、1人ずつ、または複数人をまとめて編集できます。

<div id="individual-editing" />

### 個別編集

**ユーザーを個別に編集するには：**

1. <strong>［Users（ユーザー）］</strong>タブで、対象ユーザーの行の右端にある<strong>［Actions（操作）］</strong><Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" />ボタンをクリックします。
2. メニューから<strong>［Edit（編集）］</strong>を選択します。
3. 必要に応じて、ユーザーの設定を編集します。
   * メールアドレス以外の設定は、すべて編集できます。
4. <strong>［Save（保存）］</strong>をクリックします。

<div id="multi-user-editing" />

### 複数ユーザーの一括編集

一括編集を使うと、複数ユーザーのロールを効率よく変更できます。 <strong>［Users（ユーザー）］</strong>タブの検索や絞り込みと組み合わせると、多数のユーザーを管理する際に便利です。

<div id="note" />

> 📘 **注意**
>
> 一括編集では、ユーザーの削除やAdminロールの割り当てはできません。

**複数のユーザーを編集するには：**

1. <strong>［Users（ユーザー）］</strong>タブで、編集するユーザーのチェックボックスを選択します。
   * 列見出しのチェックボックスを選択すると、表示されている全ユーザーを選択できます。
   * 現在選択されているユーザー数が、検索ボックスの右側に表示されます。[アカウント所有者](/docs/user-management-for-ad-networks#特別な権限を持つadminロール)は選択できず、選択ユーザー数にも含まれません。
2. 表の右上に表示される<strong>［Role（ロール）］</strong>ボタンをクリックします。
3. 必要な変更を行います。変更は、選択したすべてのユーザーに適用されます。
4. 編集したユーザーは表内で強調表示され、保存後の状態で表示されます。この時点ではまだ変更は確定していません。次の手順で内容を確認し、保存またはキャンセルできます。
5. 変更内容を確認します。確定するには<strong>［Save（保存）］</strong>、変更を取り消すには<strong>［Cancel（キャンセル）］</strong>をクリックします。

<div id="deleting-users" />

## ユーザーの削除

**ユーザーを削除するには：**

1. <strong>［Users（ユーザー）］</strong>タブで、対象ユーザーの行の右端にある<strong>［Actions（操作）］</strong>ボタン<Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" />をクリックします。
2. メニューから<strong>［Delete（削除）］</strong>を選択します。

<div id="special-situations-and-additional-procedures" />

## 特殊なケースと追加の手順

<div id="managing-temp-roles" />

<Accordion title="移行用ロールの管理">

以前のユーザー管理システムを利用していたアカウントでは、新システムへの移行時に権限が変わらないよう、既存ユーザーに[移行用ロール](/docs/user-management-for-ad-networks#移行用ロールtemp-roleという例外)が割り当てられました。

* 同じ権限を持つユーザーには、同じ移行用ロールが割り当てられました。
* [［Roles（ロール）］タブ](/docs/user-management-for-ad-networks#rolesロールタブ)で、各移行用ロールの権限と、現在割り当てられているユーザーの一覧を確認できます。

<div id="temp-role-limitations" />

#### 移行用ロールの制限事項

移行用ロールは、以前のユーザー管理システムから円滑に移行するために設けられたものです。そのため、以下の制限があります。

* 移行用ロールを、ほかの新規ユーザーや既存ユーザーに割り当てることはできません。
* 移行用ロールのユーザーに、別の移行用ロールを割り当てることはできません。
* 移行用ロールから定義済みロールに変更したユーザーは、元の移行用ロールにも、別の移行用ロールにも戻せません。
* ある移行用ロールに属する最後のユーザーがそのロールから外れると、そのロールはアカウントに表示されなくなります。

<div id="example-1" />

> 📄 **例**
>
> 以前のユーザー管理システムを利用していたアカウントを例に説明します。 DianaとEdwardは、新システムへの移行時点ですでに登録されていたユーザーです。現在、DianaにはTemp role 1、EdwardにはTemp role 2が割り当てられています。
>
> * 新たにFionaを採用したとします。 Fionaには、AdminまたはMarketingロールを割り当てられます。ただし、Temp role 1やTemp role 2を割り当てることはできません。
> * DianaをTemp role 1からTemp role 2に変更することはできません。ただし、AdminまたはMarketingロールは割り当てられます。
> * DianaをTemp role 1からMarketingロールに変更すると、その後Temp role 1に戻すことはできません。
> * DianaがTemp role 1の最後のユーザーだった場合、Marketingロールに変更した時点で、Temp role 1はアカウントに表示されなくなります。

<div id="changing-the-account-owner" />

<Accordion title="アカウント所有者の変更">

すべての管理者がアカウント所有者と同じ権限を持つため、通常はアカウント所有者を変更する必要はありません。変更が必要な場合は、以下の手順を実行してください。

<div id="important-1" />

> 🚧 **重要！**
>
> 開始前に、以下の点を確認してください。
>
> アカウント所有者の変更は、以下の手順に沿って手動で行う必要があります。 <strong>［User management（ユーザー管理）］</strong>画面からは変更できません。

<div id="1send-your-request-via-the-chat-widget" />

#### 手順1 ｜ チャットウィジェットからの依頼

アカウント所有者の変更を依頼するには、<Anchor target="_blank" href="https://hq1.appsflyer.com/apps/search?openAssistant=true">こちらのリンク</Anchor>を開くか、メニューバーの右上にある［Help（ヘルプ）］ボタンをクリックし、チャットウィジェットを開きます。チャットに、以下の情報を入力してください。

* 変更前のアカウント所有者の氏名
* 新しいアカウント所有者の氏名、役職、メールアドレス

<div id="2next-steps" />

#### 手順2 ｜ 変更後の対応

変更が完了すると、AppsFlyerから通知メールが届きます。

* 以前のアカウント所有者が引き続きAppsFlyerアカウントを利用する場合は、その人の<Anchor target="_blank" href="/marketers/ja/docs/user-management#creating-users">ユーザーを新たに作成</Anchor>し、新しいロールを割り当ててください。
* token v2を使用するAPIは、アカウント所有者を変更しても影響を受けません。  <Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">トークン管理の詳細</Anchor>。

</Accordion>

<div id="troubleshooting-can-t-create-this-user" />

<Accordion title="「Can't create this user」と表示される場合の対処方法">

新しいユーザーのメールアドレスを入力した際に、*「Can’t create this user（このユーザーを作成できません）」*と表示される場合、通常は、そのメールアドレスが自社または別のアカウントのAppsFlyerユーザーにすでに登録されています。状況に応じて、以下の手順を実行してください。

自社アカウントに登録されているユーザーの場合：

* ユーザーがアカウントを有効化済みか確認します。未有効化の場合は、必要に応じて[招待を再送信](/docs/user-management-for-ad-networks#resending-a-user-invitation)します。
* 有効化済みの場合は、そのユーザーに、登録済みのメールアドレスで再度ログインするよう依頼します。必要に応じて、<strong>［Forgot password（パスワードを忘れた場合）］</strong>の手順に従うよう案内します。

別のアカウントでそのメールアドレスを使用している場合や、どのアカウントで使用しているか不明な場合は、以下のいずれかの方法で対応します。

* 別のアカウントからユーザーを削除し、自社アカウントに追加します。この操作には、自分または対象ユーザーが、別のアカウントで必要な権限を持っている必要があります。
* 別のメールアドレスを使って、自社アカウントに追加します。実際にメールを受信できる、有効なメールアドレスを使用してください。
* <Anchor target="_blank" href="/partners/ja/docs/using-the-partner-assistant-chatbot">Partner Assistantチャットボット</Anchor>から、AppsFlyerのパートナー向けサポートにお問い合わせください。

</Accordion>

<div id="resending-a-user-invitation" />

<Accordion title="ユーザー招待の再送信">

新しいユーザーに[アカウント有効化の招待メール](/docs/user-management-for-ad-networks#ユーザーアカウントの有効化)が届かない場合や、48時間以内に有効化しなかった場合は、以下の手順でメールを再送信できます。

1. <strong>［Users（ユーザー）］</strong>タブで、<strong>［Actions（操作）］</strong>ボタンをクリックします。 <Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" /> このボタンは、対象ユーザーの行の右端にあります。
   * アカウントがまだ有効化されていないため、ユーザーには引き続き封筒アイコン![pending_invitation_icon.png](https://files.readme.io/68ac08ab6e52191a592350f82996f7ade9d181773d0bdbc6e2cb60315b60a8f2-16162502609553.png)が表示されています。
2. メニューから<strong>［Resend email invite（招待メールを再送信）］</strong>を選択します。

</Accordion>

<div id="resetting-twofactor-authentication-2fa" />

<Accordion title="2要素認証（2FA）のリセット">

アカウントで2FAを使用している場合、ユーザーの2FA設定をリセットする必要が生じることがあります。以下の手順を実行してください。

1. <strong>［Users（ユーザー）］</strong>タブで、対象ユーザーの行の右端にある<strong>［Actions（操作）］</strong>ボタン<Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" />をクリックします。
2. メニューから<strong>［Reset 2FA（2FAをリセット）］</strong>を選択します。

**注意：** 管理者は、自分自身と[アカウント所有者](/docs/user-management-for-ad-networks#特別な権限を持つadminロール)を除く、ほかの管理者の2FAをリセットできます。アカウント所有者の2FAをリセットするには、<Anchor target="_blank" href="/partners/ja/docs/using-the-partner-assistant-chatbot">Partner Assistantチャットボット</Anchor>から、AppsFlyerのパートナー向けサポートにお問い合わせください。

</Accordion>

</Accordion>

<div data-zendesk-anchors="background=%E5%9F%BA%E6%9C%AC%E6%83%85%E5%A0%B1 h_01HEN51924E23493MKXPEKHS03=%E5%9F%BA%E6%9C%AC%E6%83%85%E5%A0%B1 more-about-roles=%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HEN51924R007XNM3N45CA73A=%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HEN51924WBY63ASRGH7ZQFP4=%E4%BE%8B temp-roles%E2%80%94an-exception-to-the-rule=%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%ABtemp-role%E3%81%A8%E3%81%84%E3%81%86%E4%BE%8B%E5%A4%96 h_01HEN51924DT5GVPMJBQD3ZY9R=%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%ABtemp-role%E3%81%A8%E3%81%84%E3%81%86%E4%BE%8B%E5%A4%96 admin%E2%80%94a-special-role=%E7%89%B9%E5%88%A5%E3%81%AA%E6%A8%A9%E9%99%90%E3%82%92%E6%8C%81%E3%81%A4admin%E3%83%AD%E3%83%BC%E3%83%AB h_01HEN51924G6GXVH8HH5DAWZ26=%E7%89%B9%E5%88%A5%E3%81%AA%E6%A8%A9%E9%99%90%E3%82%92%E6%8C%81%E3%81%A4admin%E3%83%AD%E3%83%BC%E3%83%AB user-management-page=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2 h_01HEN51924PQEM4R974HMWPH98=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2 users-tab=users%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%BF%E3%83%96 h_01HEN51924RDZFSJN0KN0YJFND=users%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%BF%E3%83%96 roles-tab=roles%E3%83%AD%E3%83%BC%E3%83%AB%E3%82%BF%E3%83%96 h_01HEN519249AHVKGM5CDTXPEP7=roles%E3%83%AD%E3%83%BC%E3%83%AB%E3%82%BF%E3%83%96 creating-a-user=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%BD%9C%E6%88%90 h_01HEN51924C56PAKQYTQM05DMV=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%BD%9C%E6%88%90 h_01HEN519241VD35W7AYQ08NMHJ=%E9%87%8D%E8%A6%81 becoming-an-active-user=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96 h_01HEN51924F0G8287RP08EB464=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96 editing-users=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E7%B7%A8%E9%9B%86 01HEPXYXV78HEXK5SD4QBDGEGH=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E7%B7%A8%E9%9B%86 individual-editing=%E5%80%8B%E5%88%A5%E7%B7%A8%E9%9B%86 h_01HEN51924AP4TT97C2X5CRB35=%E5%80%8B%E5%88%A5%E7%B7%A8%E9%9B%86 multiuser-editing=%E8%A4%87%E6%95%B0%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%B8%80%E6%8B%AC%E7%B7%A8%E9%9B%86 h_01HEN519246HC2M4BB35GR29SQ=%E8%A4%87%E6%95%B0%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%B8%80%E6%8B%AC%E7%B7%A8%E9%9B%86 h_01HEN51925ZWQ8V3XJNAD4F4V9=%E6%B3%A8%E6%84%8F deleting-users=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%89%8A%E9%99%A4 h_01HEN51925Q9P2GFJWWWW9MMQ2=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%89%8A%E9%99%A4 special-situations-and-additional-procedures=%E7%89%B9%E6%AE%8A%E3%81%AA%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%A8%E8%BF%BD%E5%8A%A0%E3%81%AE%E6%89%8B%E9%A0%86 h_01HEN51925JBC3R887CVFNFA27=%E7%89%B9%E6%AE%8A%E3%81%AA%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%A8%E8%BF%BD%E5%8A%A0%E3%81%AE%E6%89%8B%E9%A0%86 h_01HEN519258745RNY4RNT4MWK6=managing-temp-roles temp-role-limitations=%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%AE%E5%88%B6%E9%99%90%E4%BA%8B%E9%A0%85 h_01HEN51925REZEKBA501T0RMME=%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%AE%E5%88%B6%E9%99%90%E4%BA%8B%E9%A0%85 h_01HEN51925FMKJ5D7BE93GVN2G=%E4%BE%8B-1 h_01HEN51925J3NKAJSKYEF9AMMJ=changing-the-account-owner h_01HEN51925FR6AGT1M2YHJJB6A=%E9%87%8D%E8%A6%81-1 1%E2%80%93send-an-email-request=%E6%89%8B%E9%A0%861--%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%82%A6%E3%82%A3%E3%82%B8%E3%82%A7%E3%83%83%E3%83%88%E3%81%8B%E3%82%89%E3%81%AE%E4%BE%9D%E9%A0%BC h_01HEN51925GQGFAZYRTHPBBXA2=%E6%89%8B%E9%A0%861--%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%82%A6%E3%82%A3%E3%82%B8%E3%82%A7%E3%83%83%E3%83%88%E3%81%8B%E3%82%89%E3%81%AE%E4%BE%9D%E9%A0%BC 2%E2%80%93next-steps=%E6%89%8B%E9%A0%862--%E5%A4%89%E6%9B%B4%E5%BE%8C%E3%81%AE%E5%AF%BE%E5%BF%9C h_01HEN51925SPRA034581N8BWYK=%E6%89%8B%E9%A0%862--%E5%A4%89%E6%9B%B4%E5%BE%8C%E3%81%AE%E5%AF%BE%E5%BF%9C troubleshooting-can%E2%80%99t-create-this-user=troubleshooting-can-t-create-this-user h_01HEN51925YAY0E37S799S7S1J=troubleshooting-can-t-create-this-user h_01HEN519253VMNBPNW61M10QZW=resending-a-user-invitation h_01HEN51925C7X1AEM2FJ6152Z1=resetting-twofactor-authentication-2fa" />
