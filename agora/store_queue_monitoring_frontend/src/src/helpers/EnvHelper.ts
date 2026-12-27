const windowConfig: any = window;

//handles getting variables from either the window or the build
export const getEnvVariable = (key: string): string | undefined => {
    var value = undefined;

    if (windowConfig._env_ && windowConfig._env_[key]) {
        value = windowConfig._env_[key];
    } else if (import.meta.env[key]) {
        value = import.meta.env[key] ?? "";
    } else {
        console.error(`Env variable ${key} not found`);
    }
    return value;
};
