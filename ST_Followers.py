
def Followers(
  twitter_domain,ct0,auth_token,guest_id,target_user_id,cursor
):
  import requests
  import json
  import CommonFunction
  import Get_XClientTransactionId
  import Get_XXpForwarded
  import CommonFunction
  
  query_id = 'RE3xM4v1QcKYtlhEEcEuig'
  query_parameter = CommonFunction.CreateQueryParameter_FollowingOrFollowers(query_id,target_user_id,cursor)
  
  url = "https://" + twitter_domain + "/i/api/graphql/" + query_id + "/Followers?" + query_parameter

  #XCTIを生成する。これがうまくいけば、引数のXCTIは不要になる
  xcti_res = Get_XClientTransactionId.Get_XClientTransactionId(
    ct0,auth_token,url,"GET"
  )
  #XPFFも取得する。
  user_agent = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36'
  xpff_res = Get_XXpForwarded.Get_XXpForwarded(
    guest_id,user_agent
  )
  
  headers = {
    'Authorization': 'Bearer AAAAAAAAAAAAAAAAAAAAANRILgAAAAAAnNwIzUejRCOuH5E6I8xnZz4puTs%3D1Zv7ttfk8LF81IUq16cHjhLTvJu4FA33AGWWjCpTnA',
    'Cookie': 'auth_token=' + auth_token + '; ct0=' + ct0 + '; ',
    'x-client-transaction-id': xcti_res["created_XCTI"],
    'x-csrf-token': ct0,
    'User-Agent': user_agent,
    'x-xp-forwarded-for' : xpff_res["Encrypted"],
    "content-type": "application/json"
  }

  params ={
    #'muteHttpExceptions': 'true'
  }
  
  #リクエストパラメータチェック
  print('twitter_domain = ' + twitter_domain)
  print('target_user_id = ' + target_user_id)
  print('ct0 = ' + ct0)
  print('auth_token = ' + auth_token)
  print('x-client-transaction-id = ' + xcti_res["created_XCTI"])
  print('cursor = ' + cursor)
  
  try:
    
    print("リクエストURL：" + url)
    
    # GETリクエストを送信
    response = requests.get(url, headers=headers,params=params)
  
    # レスポンスのステータスコードを表示
    print('ステータスコード:', response.status_code)

    #ステータスコードが200番台ではないのにexceptに飛んでくれないことがある、その対策
    #検知条件：ステータスコードを100で割ったときの商が2でない
    if response.status_code // 100 != 2:
      return {
        "code" : response.status_code,
        "message" : CommonFunction.Create_HTTPErrorMessage(response.status_code,response.text)
      }

    #レスポンスをjson形式に変換
    jsonData = response.json()
    
  except requests.exceptions.RequestException as e:
    #httpステータスコードが200番台でなかった場合、except句に流れる
    print("エラー : ",e)
    #エラーレスポンスを戻り値としてそのまま返却
    return e
  
  #レスポンスデータを戻り値としてそのまま返却
  return jsonData
