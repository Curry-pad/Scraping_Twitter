#うまくいかない
def Write_ExecuteLog(write_text):

  import os
  import datetime
  
  #フォルダがない場合は作る
  if os.path.isdir("Log") != True:
    os.mkdir('./Log')
    print("フォルダを作りました")

  #ファイルがない場合は作る
  #ファイルをフォルダの中に作りたい
  fileName = str(datetime.date.today()) + ".log"

  #ファイル名：Log_yyyy-mm-dd.log
  filePath = "./Log/" + fileName
  
  #if os.path.isfile(filePath) != True:
  #  print("ファイルがない")
  
  with open(filePath, "w") as o:
    print("[" + str(datetime.datetime.now()) + "]" + write_text, file=o)
  

def Create_HTTPErrorMessage(status_code,detail):
  return "Request Failed for Scraping Twitter by Python returned code " + str(status_code) + "\n" + detail

#「フォロー中ユーザ取得」もしくは「支持者ユーザ取得」APIのクエリパラメータ(エンドポイントURLの「?」以降の部分)を作成する
#cursorは、リクエストパラメータとしてクライアントから送られたものをそのまま渡してもらえばおｋ、ない場合は「undefined」が渡ってくる想定
def CreateQueryParameter_FollowingOrFollowers(query_id,target_user_id,cursor):

  #カーソルが送られなかった場合
  if cursor == 'undefined':
    cursor = ''

  #query_idは、フォロー中ユーザAPIと支持者ユーザAPIとで違うので、引数でもらう
  
  #cursorは引数としてもらうが、「count」の後、「includePromotedContent」の手前に入れること。
  variables = "variables=%7B%22userId%22%3A%22" + target_user_id + "%22%2C%22count%22%3A20%2C" + cursor + "%22includePromotedContent%22%3Afalse%2C%22withGrokTranslatedBio%22%3Atrue%7D"
  features = "features=%7B%22rweb_video_screen_enabled%22%3Afalse%2C%22rweb_cashtags_enabled%22%3Atrue%2C%22responsive_web_jetfuel_supplementary_frame_enabled%22%3Afalse%2C%22profile_label_improvements_pcf_label_in_post_enabled%22%3Atrue%2C%22responsive_web_profile_redirect_enabled%22%3Atrue%2C%22rweb_tipjar_consumption_enabled%22%3Afalse%2C%22verified_phone_label_enabled%22%3Afalse%2C%22creator_subscriptions_tweet_preview_api_enabled%22%3Atrue%2C%22responsive_web_graphql_timeline_navigation_enabled%22%3Atrue%2C%22premium_content_api_read_enabled%22%3Afalse%2C%22communities_web_enable_tweet_community_results_fetch%22%3Atrue%2C%22c9s_tweet_anatomy_moderator_badge_enabled%22%3Atrue%2C%22responsive_web_grok_analyze_button_fetch_trends_enabled%22%3Afalse%2C%22responsive_web_grok_analyze_post_followups_enabled%22%3Atrue%2C%22rweb_cashtags_composer_attachment_enabled%22%3Atrue%2C%22responsive_web_jetfuel_frame%22%3Atrue%2C%22rweb_sports_post_context_enabled%22%3Atrue%2C%22x_elections_post_context_enabled%22%3Atrue%2C%22responsive_web_grok_share_attachment_enabled%22%3Atrue%2C%22responsive_web_grok_annotations_enabled%22%3Atrue%2C%22articles_preview_enabled%22%3Atrue%2C%22responsive_web_edit_tweet_api_enabled%22%3Atrue%2C%22rweb_conversational_replies_downvote_enabled%22%3Afalse%2C%22graphql_is_translatable_rweb_tweet_is_translatable_enabled%22%3Atrue%2C%22view_counts_everywhere_api_enabled%22%3Atrue%2C%22longform_notetweets_consumption_enabled%22%3Atrue%2C%22responsive_web_twitter_article_tweet_consumption_enabled%22%3Atrue%2C%22content_disclosure_indicator_enabled%22%3Atrue%2C%22content_disclosure_ai_generated_indicator_enabled%22%3Atrue%2C%22responsive_web_grok_show_grok_translated_post%22%3Atrue%2C%22responsive_web_grok_analysis_button_from_backend%22%3Atrue%2C%22post_ctas_fetch_enabled%22%3Afalse%2C%22freedom_of_speech_not_reach_fetch_enabled%22%3Atrue%2C%22standardized_nudges_misinfo%22%3Atrue%2C%22tweet_with_visibility_results_prefer_gql_limited_actions_policy_enabled%22%3Atrue%2C%22longform_notetweets_rich_text_read_enabled%22%3Atrue%2C%22longform_notetweets_inline_media_enabled%22%3Afalse%2C%22responsive_web_nested_quote_preview_enabled%22%3Atrue%2C%22responsive_web_grok_image_annotation_enabled%22%3Atrue%2C%22responsive_web_grok_imagine_annotation_enabled%22%3Atrue%2C%22responsive_web_made_on_x_label_enabled%22%3Afalse%2C%22responsive_web_grok_community_note_auto_translation_is_enabled%22%3Atrue%2C%22responsive_web_enhance_cards_enabled%22%3Afalse%7D"

  return variables + "&" + features

  
