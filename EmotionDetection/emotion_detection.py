import requests
import json

def emotion_detector(text_to_analyse):

    # URL of the sentiment analysis service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
     
    # Constructing the request payload in the expected format
    myobj = { "raw_document": { "text": text_to_analyse } }
   
    # Custom header specifying the model ID for the sentiment analysis service
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
   
    # Sending a POST request to the sentiment analysis API
    response = requests.post(url, json=myobj, headers=header)

    # Parse the response from the API
    formatted_response = json.loads(response.text)
    # If the response status code is 400, fill with None values
    emotion_results = {'anger': None, 'disgust': None,
        'fear': None, 'joy': None, 'sadness': None, 
        'dominant_emotion': None}
    if response.status_code != 400 and text_to_analyse:
        anger_score = formatted_response['emotionPredictions'][0]['emotion']['anger']
        disgust_score = formatted_response['emotionPredictions'][0]['emotion']['disgust']
        fear_score = formatted_response['emotionPredictions'][0]['emotion']['fear']
        joy_score = formatted_response['emotionPredictions'][0]['emotion']['joy']
        sadness_score = formatted_response['emotionPredictions'][0]['emotion']['sadness']
        emotion_results = {'anger': anger_score,
        'disgust': disgust_score, 'fear': fear_score, 
        'joy': joy_score, 'sadness': sadness_score}
        emotion_results['dominant_emotion'] = max(emotion_results, key=emotion_results.get)

    return emotion_results