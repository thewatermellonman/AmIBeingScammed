12/11/2026, 12pm

I figured I should probably start a journal to actually remember how my code works and what I'm doing. Here is a summary of all I've been doing.

I started with a tutorial for analyzing spam sms data. My plan was to ship that with an html front end, but I thought that was boring.

For now, my training data is made by AI. I want to create a form for input from actual humans, but for building purposes, I just needed something to use.

Currently, the model is in two chunks.
The brainrot recognition, and the voice recognition.

The brainrot recognition model works as such:

The code takes a dataset of rotted and non-rotted sentences, converts it into numbers, uses the Naive-Bayes formula to figure out which is which, and then exports it as a joblib file.
Another program then takes the joblib and predicts wether a user input sentence is brainrot or not. That models uses a combination of the machine learning model and a list of hard triggers. 

The voice recognition has not been connected yet. I started by simply measuring audio unput. I followed vosk-api's python examples. My code loads vosk's small english model, records audio and adds it to a queue, and then is fed into the model's recognition.
I am currently working on how to improve the voice recognition model to be accurate, then to pick up slang, and then to connect to my already made brainrot model.

I'm super excited so far though, this is my biggest project yet!!

12/11/26

I'm currently expanding on the idea of having a user submission form. 
I want to have a place on this website where users can submit brainrot words and rate how brainrotted a sentence is.
Hopefully, this data will go into my datasets, where I can improve my model based off of real submissions.
Having that would also let me keep it up to date, as slang changes really quickly. 
Like I was literally scrolling yesterday, and seeing a flood of new words that could be considered "brainrot"