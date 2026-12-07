---
title: アトリビューションリンクでのコスト送信 ｜ アドネットワーク向け
metadata:
  keywords:
    - cost sharing
    - cost
    - Agencies
    - Ad Networks
    - Partners
    - Marketers
    - ROI360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-maytav-avnat
    - Marketers
    - ROI360
    - Ad Networks
  created_at: '2017-02-12T14:54:50Z'
  edited_at: '2026-11-12T12:03:44Z'
  id: 115000748446
  locale: ja
  section: Cost sharing for ad networks
  section_id: 6551141756177
  url: https://support.appsflyer.com/hc/ja/articles/115000748446
---
> **概要：** アドネットワークは、広告がクリックされるたびにコストを送信できます。

広告主は、AppsFlyer管理画面のデータを基に広告予算の配分を判断し、どこに投資すべきかを把握しています。その判断において自社のアドネットワークを評価してもらうには、AppsFlyerへのコストデータの共有が欠かせません。

広告主は、パートナーをROI順に並べ替えて、成果の高いパートナーを確認することがよくあります。コストデータのないパートナーは、常に一覧の下位に表示されます。

<Image align="center" alt="" src="https://files.readme.io/ce5b7a7c4af1c016f4f8b2ad72c96c36456a73513e0ba19b8049e1e6fd286ef6-115002046163.png" />

<div id="how-to-share-cost" />

## コストの共有方法

AppsFlyerのアトリビューションURLでユーザーレベルのコストデータを送信する方法には、暗号化せずに送信する方法と、暗号化して送信する方法の2つがあります。暗号化して送信する場合、パートナーはクリックのアトリビューションURLにコストの値を含められます。

**暗号化しないコストデータ**は、クリックURLに次の3つのパラメータを直接指定することで送信できます。

* af\_cost\_model=CPI（現在、AppsFlyerのレポートで表示できるコストモデルはCPIのみです）
* af\_cost\_value=`{insert CPI value, for example: 1.00}`（CPIの値を指定します。例：1.00）  
  **注意**：1未満の値には、小数点の前に0が必要です。例：0.05。
* 3文字の通貨コードを指定します（af\_cost\_currency=`{insert 3 letter currency code. If blank we will assume USD}`）。空欄の場合はUSDとして扱われます。

*注意*：アトリビューションリンクではどのコストモデルも送信できますが、管理画面でコストデータの表示に対応しているのは、現在CPIのみです。その他のコストモデルは、ローデータレポートで確認できます。

暗号化せずにコストを送信するアトリビューションリンクの例：

```http
https://app.appsflyer.com/id554782625?pid=mediasource_int&c=campaignName&idfa=ABCDEFGH-ABCD-ABCD-ABCD- 
A12345678910&af_siteid=12345&af_cost_model=CPI&af_cost_value=1.00&af_cost_currency=USD
```

**暗号化したコストデータ**

アトリビューションURLに実際のコストの値を表示したくない場合は、コストのパラメータを暗号化できます。コストデータの暗号化には、AESベースの暗号化方式を使用します。暗号化したコストの値を生成するには、コストモデル、金額、通貨に加え、アドネットワーク固有のキーが必要です。

暗号化の手順：

1. 担当のPSEチームに、**アドネットワークの暗号化キー**の発行を依頼します。お問い合わせには、<Anchor target="_blank" href="https://files.readme.io/4ffee2d005a7d03c3433c983d8d5a5a2ea0f1a0d7d0266cf5625d6f593c47505-51858295256977.gif">Partner Assistantウィジェット</Anchor>を使用してください。
2. 以下のAES暗号化方式を使用して、必要な4つの値（**アドネットワークのキー、コストの金額、コストモデル、コストの通貨**）を暗号化します。
3. 生成された暗号化済みの値を、AppsFlyerのアトリビューションURLの**af\_enc\_data=** パラメータに追加します。

暗号化した値を送信するアトリビューションリンクの例：

https://app.appsflyer.com/id554782625?pid=mediasource_int&c=campaignName&idfa=ABCDEFGH-ABCD-ABCD-ABCD-A12345678910&af_siteid=12345 **&af\_enc\_data=DvVvQRow%2F2N0LiQGZh0wvwucFygbll9IwAMSN%2B%2BDQxo%3D**

**注意：** 広告主のアトリビューションリンクで暗号化したコストデータを送信するには、アドネットワークがAppsFlyerとのコスト暗号化連携を完了している必要があります。

<div id="aes-encryption-process" />

## AESによる暗号化の処理

暗号化には、<Anchor target="_blank" href="https://en.wikipedia.org/wiki/Advanced_Encryption_Standard">**AESアルゴリズム**</Anchor>を使用し、ブロックモードは<Anchor target="_blank" href="https://en.wikipedia.org/wiki/Block_cipher_mode_of_operation#Electronic_Codebook_.28ECB.29">**ECB**</Anchor>、パディング方式は<Anchor target="_blank" href="https://en.wikipedia.org/wiki/Padding_(cryptography)#PKCS7">**PKCS5**</Anchor>を指定します。その後、<Anchor target="_blank" href="https://en.wikipedia.org/wiki/Base64">**暗号化したデータをBase64エンコード**</Anchor>し、最後にその結果を<Anchor target="_blank" href="https://en.wikipedia.org/wiki/Percent-encoding">**URLエンコード**</Anchor>します。

実装に使用する技術や言語は問いません。以下に、PHP、Java、Pythonの例を示します。

PHP

```php
<?php
$f = fopen( 'php://stdin', 'r' );
echo "Enter private key: ";
$private_key = trim(fgets($f));
echo "Enter cost model: ";
$cost_model = trim(fgets($f));
echo "Enter cost value : ";
$cost_value = trim(fgets($f));
echo "Enter cost currency : ";
$cost_currency = trim(fgets($f));
$params = array(
	'af_cost_model' => $cost_model,
	'af_cost_value' => $cost_value,
	'af_cost_currency' => $cost_currency
);
$query_str = http_build_query($params);
$block_size = mcrypt_get_block_size(MCRYPT_RIJNDAEL_128, MCRYPT_MODE_ECB);
$padding_size = $block_size - (strlen($query_str) % $block_size);
$padded_query_str = $query_str . str_repeat(chr($padding_size), $padding_size);
$enc_raw = mcrypt_encrypt(MCRYPT_RIJNDAEL_128, $private_key, $padded_query_str, "ecb");
$enc_b64 = base64_encode($enc_raw);
$enc_url_encoded = urlencode($enc_b64);
echo "\n\n\r";
echo "Private key: " . $private_key . "\r\n";
echo "Query string: " . $query_str . "\r\n";
echo "\n\r";
echo "Encrypted query string: " . $enc_url_encoded . "\r\n";
fclose( $f );
?>
```

Java

```java
private static final String CIPHER_ALGORITHM = "AES/ECB/PKCS5Padding";
private static final String encryptionKey = "XXXXXXXXXXXXXXXX"; // secret key provided by appsflyer
private static final SecretKeySpec key = new SecretKeySpec(encryptionKey.getBytes(), "AES");
public static void main(String[] args) throws Exception {
  String queryParams = "bid_value=0.01&bid_type=cpc";
  String cipher = encrypt(queryParams);
  System.out.println(cipher);
}
public static String encrypt(String str) throws Exception {
  Cipher cipherEncrypt = Cipher.getInstance(CIPHER_ALGORITHM);
  cipherEncrypt.init(Cipher.ENCRYPT_MODE, key);
  byte[] cipher = cipherEncrypt.doFinal(str.getBytes("UTF-8"));
  String b64 = encode64(cipher);
  String result = urlencode(b64);
  return result;
}
```

Python

```python
import sys
import base64
import urllib
from Crypto.Cipher import AES
def read_number(t):
  try:
    start = input("enter " + t + ": ")
    start = float(start)
    return start
  except ValueError:
    print("\n\r" + t + " must be a number")
    exit()
def encrypt (secret_key, msg):
  cipher = AES.new(secret_key, AES.MODE_ECB)
  ciphertext = cipher.encrypt(msg)
  return ciphertext
def padding (data):
  length = 16 - (len(data) % 16)
  data += chr(length)*length
  return data

secret_key = input("enter secret key: ").strip()
currency = input("enter cost currency: ").strip()
model = "CPI"
if len(currency) == 3:
  currency = currency.upper()
else:
  print("currency must have 3 character (e.g. USD)")
  exit()
start = read_number("starting value")
end = read_number("final value")
step = read_number("step")
if end >= start:
  while start <= end:
    msg = "af_cost_currency=%s&af_cost_model=%s&af_cost_value=%.2f" % (currency, model, start)
    msg = padding(msg)
    enc = encrypt(secret_key, msg)
    start += step
print(msg)
print(urllib.quote_plus(base64.b64encode(enc)))
```

<div id="which-networks-support-cost-reporting" />

## コスト送信に対応しているアドネットワーク

アトリビューションリンクでのコスト送信に対応しているアドネットワークの一覧は、<Anchor target="_blank" href="/marketers/ja/docs/view-aggregated-cost-data-for-attribution-links#ad-networks-providing-cost-by-click-data">こちら</Anchor>を参照してください。

API経由のコスト送信に対応しているアドネットワークの一覧は、<Anchor target="_blank" href="/marketers/ja/docs/roi360-cost-aggregation-overview#ad-networks-supporting-cost-api">こちら</Anchor>を参照してください。

<div data-zendesk-anchors="how-to-share-cost=%E3%82%B3%E3%82%B9%E3%83%88%E3%81%AE%E5%85%B1%E6%9C%89%E6%96%B9%E6%B3%95 h_01J292SNHC1B88FBJJW1PY5YT2=%E3%82%B3%E3%82%B9%E3%83%88%E3%81%AE%E5%85%B1%E6%9C%89%E6%96%B9%E6%B3%95 aes-encryption-process=aes%E3%81%AB%E3%82%88%E3%82%8B%E6%9A%97%E5%8F%B7%E5%8C%96%E3%81%AE%E5%87%A6%E7%90%86 h_01J292SNHCFG8QP8KK058EVEVQ=aes%E3%81%AB%E3%82%88%E3%82%8B%E6%9A%97%E5%8F%B7%E5%8C%96%E3%81%AE%E5%87%A6%E7%90%86 which-networks-support-cost-reporting=%E3%82%B3%E3%82%B9%E3%83%88%E9%80%81%E4%BF%A1%E3%81%AB%E5%AF%BE%E5%BF%9C%E3%81%97%E3%81%A6%E3%81%84%E3%82%8B%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF h_01J292SNHCVFR5GW4ECBYM63S6=%E3%82%B3%E3%82%B9%E3%83%88%E9%80%81%E4%BF%A1%E3%81%AB%E5%AF%BE%E5%BF%9C%E3%81%97%E3%81%A6%E3%81%84%E3%82%8B%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF" />
