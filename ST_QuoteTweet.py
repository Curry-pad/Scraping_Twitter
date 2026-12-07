
#メンテナンス性向上のため、このAPIは、今後は利用しないのが望ましい。
#引用RT取得がしたいときは、API「ST_SearchTimeLine」を、検索クエリ「quoted_tweet_id:ツイートID」で呼ぶことで、同じ効果が得られる。
#一応、万が一のために動くようにはしてある。申し訳程度に、引数はツイートIDで受け取り、SearchTimeLineに送る前に検索クエリに置き換えてから渡している。
def QuoteTweet(
  twitter_domain,ct0,auth_token,target_tweet_id,cursor,max_count,T_L_Param
):

  import ST_SearchTimeLine
  
  query = "quoted_tweet_id:" + target_tweet_id

  jsonData = ST_SearchTimeLine.SearchTimeLine(
    twitter_domain,ct0,auth_token,query,cursor,max_count,T_L_Param
  )
  
  #レスポンスデータを戻り値としてそのまま返却
  return jsonData
