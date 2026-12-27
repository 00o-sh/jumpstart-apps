# Setting env vars
The `.env` file can be used for local development. To allow for runtime setting of variables the Docker file will use the `.env` file as a template for variable replacement and overwrite the variables with passed in variables. This is to overcome the limitation that the react app has already been compiled.

# Development

The app is built with [Vite](https://vite.dev) and tested with [Vitest](https://vitest.dev). It needs Node.js 22.12 or newer.

- `npm start`: runs the app on port 3000. Set `BACKEND_API_URL` and `AI_API_URL` to pass `/api` and `/ai` requests on to those servers.
- `npm test`: runs the tests once.
- `npm run build`: checks the types and writes the production build to the `build` folder.
