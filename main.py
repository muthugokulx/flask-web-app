from website import create_app

app = create_app()

#This if condition is to run the web server when we call the main file, if we didn't have this if condition it will run when the main file is imported
if __name__ == "__main__" :
    app.run(debug=True)
