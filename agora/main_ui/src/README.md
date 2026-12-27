# Agora UI

The web app of Jumpstart Agora, with a page for each role. It is built with [Vite](https://vite.dev) and tested with [Vitest](https://vitest.dev).

## Running the app

You need Node.js 22.12 or newer. The container image uses version 24. With [nvm](https://github.com/nvm-sh/nvm), run `nvm install 24`.

```bash
git clone https://github.com/00o-sh/jumpstart-apps.git
cd jumpstart-apps/agora/main_ui/src
npm install
npm start
```

Then open one of the pages:

- http://localhost:3000
- http://localhost:3000/storemanager
- http://localhost:3000/maintenanceworker
- http://localhost:3000/shopper

The other commands are:

- `npm test`: runs the tests once.
- `npm run build`: checks the types and writes the production build to the `build` folder.

## Settings

The app reads its data from other services. Set their addresses as environment variables, or in a `.env.local` file, before `npm start`:

| Variable | Service |
| --- | --- |
| `REACT_APP_STORE_API_URL` | Store API: cameras and zones |
| `REACT_APP_FOOTFALL_API` | Footfall AI API: camera images |
| `REACT_APP_SIMULATOR_API_URL` | Data simulator: devices, inventory and checkouts |
| `REACT_APP_CEREBRAL_API_URL` | Cerebral API: applications. With `npm start`, include the path, as in `http://<address>/Cerebral` |
| `REACT_APP_CEREBRAL_WS_URL` | Cerebral chat |

Don't set them when you build the container image. There, the app calls paths on its own server, and nginx passes them on to the addresses that you give the container in the same variables when it starts.
