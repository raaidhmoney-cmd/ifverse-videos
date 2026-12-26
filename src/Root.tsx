import React from "react";
import { Composition } from "remotion";
import { MagellanShort, MAG_FRAMES } from "./videos/magellan/Magellan";
export const Root: React.FC = () => (<>
  <Composition id="MagellanShort" component={MagellanShort} durationInFrames={MAG_FRAMES} fps={30} width={1080} height={1920} />
</>);
