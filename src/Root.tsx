import { EgyptShort, EGYPT_FRAMES } from "./videos/egypt/Egypt";
import { RomanShort, ROMAN_FRAMES } from "./videos/roman/Roman";
import React from "react";
import { Composition } from "remotion";
import { BridgeShort, BRIDGE_FRAMES } from "./videos/bridge/Bridge";
export const Root: React.FC = () => (<>
  <Composition id="EgyptShort" component={EgyptShort} durationInFrames={EGYPT_FRAMES} fps={30} width={1080} height={1920} />
  <Composition id="RomanShort" component={RomanShort} durationInFrames={ROMAN_FRAMES} fps={30} width={1080} height={1920} />
      <Composition id="BridgeShort" component={BridgeShort} durationInFrames={BRIDGE_FRAMES} fps={30} width={1080} height={1920} />
</>);
