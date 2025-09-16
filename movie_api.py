from flask import Flask, request
from flask_restful import Resource, Api
from flasgger import Swagger

app = Flask(__name__)
api = Api(app)
swagger = Swagger(app)

movies_data = [
    {"playlist_id":1,
     "playlist_name":"datenight",
     "movie_list":["The Notebook", 
                   "50 First Dates", 
                   "A Walk to Remember"]},

    {"playlist_id":2,
     "playlist_name":"action",
     "movie_list":["Die Hard", 
                   "Mad Max: Fury Road", 
                   "John Wick"]},
    {"playlist_id":3,
     "playlist_name":"comedy",
     "movie_list":["Superbad", 
                   "Step Brothers", 
                   "The Hangover"]},
]

class Movies(Resource):
    def get(self):
        """ 
        Get a list of all movies 
        ---
        responses:
          200:
            description: A list of movies
        """
        return movies_data, 200

    def post(self):
        """
        Add a new playlist
        ---
        parameters:
          - in: body
            name: Playlist
            required: true
            schema:
                id: Playlist
                required:
                    - playlist_name
                    - movie_list
                properties:
                    playlist_name:
                        type: string
                        description: The name of the playlist
                    movie_list:
                        type: array
                        items:
                          type: string
                        description: A list of movie titles
        responses:
            201:
                description: A new playlist created
            400:
                description: Bad request (missing/invalid payload)
        """
        data = request.get_json(silent=True) or {}
        # Basic validation
        if 'playlist_name' not in data or 'movie_list' not in data:
            return {"message": "playlist_name and movie_list are required"}, 400
        if not isinstance(data['movie_list'], list):
            return {"message": "movie_list must be a JSON array of strings"}, 400

        # create new id
        if len(movies_data) == 0:
            new_id = 1
        else:
            new_id = movies_data[-1]['playlist_id'] + 1

        new_playlist = {
            "playlist_id": new_id,
            "playlist_name": data['playlist_name'],
            "movie_list": data['movie_list']
        }
        movies_data.append(new_playlist)
        return new_playlist, 201
    
# Routes 
api.add_resource(Movies, '/movies')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
    
    