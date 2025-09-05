from flask import Flask, request, render_template
import pickle

# Load models
df = pickle.load(open('df.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Recommendation function
def recommendation(song_df):
    idx = df[df['song'] == song_df].index[0]
    distances = sorted(list(enumerate(similarity[idx])), reverse=True, key=lambda x: x[1])

    songs = []
    for m_id in distances[1:21]:
        songs.append(df.iloc[m_id[0]].song)

    return songs

# Flask app
app = Flask(__name__)

# Home page
@app.route('/')
def index():
    names = list(df['song'].values)
    return render_template('index.html', name=names, songs=[])

# Recommendation page
@app.route('/recom', methods=['POST'])
def mysong():
    user_song = request.form['names']
    songs = recommendation(user_song)
    names = list(df['song'].values)
    return render_template('index.html', name=names, songs=songs)

# Run app
if __name__ == "__main__":
    app.run(debug=True)
