''' Executing this function initiates the application of sentiment
    analysis to be executed over the Flask channel and deployed on
    localhost:5000.
'''
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

#Initiate the flask app
app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def sent_analyzer():
    ''' This code receives the text from the HTML interface and 
        runs emotion_detector over it using sentiment_detector()
        function. The output returned shows the emotion scores and
        its dominate emotion for the provided text.
    '''
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')
    # Pass the text to the sentiment_analyzer function and store the response
    response = emotion_detector(text_to_analyze)

    # Check if the dominant emotion is None, indicating an error or invalid input
    if response['dominant_emotion'] is None:
        return "Invalid input! Please try again."
    # Return a formatted string with the emotion scores and dominant emotion
    out_string = "For the given statement, the system response is "
    out_string += "\'anger\': " + f"{response['anger']}" + ", "
    out_string += "\'disgust\': " + f"{response['disgust']}" + ", "
    out_string += "\'fear\': " + f"{response['fear']}" + ", "
    out_string += "\'joy\': " + f"{response['joy']}" + ", "
    out_string += "\'sadness\': " + f"{response['sadness']}" + ". "
    out_string += "The dominant emotion is " + response['dominant_emotion']
    return out_string

@app.route("/")
def render_index_page():
    ''' This function initiates the rendering of the main application
        page over the Flask channel
    '''
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
