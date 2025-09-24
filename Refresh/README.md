# This is base fullstack authentication app that is based on JWT tokens
### It protects app from CSRF, XSS attacks, SQL injections
### Also I did one endpoint with caching data for test
# So let's go for installing
---
#### So, first of all you need to run redis server on your pc with 6379 port
#### After doing that you need to do your .env file and fill there blanks for good working
#### Now you can open "Backend folder in your shell and after do following commands"
``` 
poetry shell
```
```
poetry install
```
```
poetry run uvicorn main:asgi_app
```
#### Backend part is finished, so let's roll to frontend
#### Go to "Frontend" folder in the shell
#### Follow this commands step by step
```
npm install
```
```
npm run dev
```
#### So after running last command you will be able to access the site by link that was you given in terminal
# Enjoy!