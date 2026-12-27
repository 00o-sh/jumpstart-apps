import { ImgHTMLAttributes } from "react";
import floorTexture from "./floor_texture.svg";
import logo from "./logo.svg";
import iconAlert from "./icon_alert.svg";
import iconProfile from "./icon_profile.svg";
import trash from "./trash.svg";
import selfCheckout from "./self_checkout.svg";
import expressCheckout from "./express_checkout.svg";
import standardCheckout from "./standard_checkout.svg";

export { default as bgWood } from "./wood.png";
export { default as HeatMap } from "./heat_map.png";

const image = (src: string, alt = "") =>
    function Image(props: ImgHTMLAttributes<HTMLImageElement>) {
        return <img src={src} alt={alt} {...props} />;
    };

export const FloorTexture = image(floorTexture);
export const IconLogo = image(logo, "Contoso");
export const IconAlert = image(iconAlert);
export const IconProfile = image(iconProfile);
export const IconTrash = image(trash, "Delete");
export const SelfCheckout = image(selfCheckout);
export const ExpressCheckout = image(expressCheckout);
export const StandardCheckout = image(standardCheckout);
