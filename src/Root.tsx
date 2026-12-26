import React from "react";
import { Composition } from "remotion";
import { YakhchalShort, YAK_FRAMES } from "./videos/yakhchal/Yakhchal";
export const Root: React.FC = () => <Composition id="YakhchalShort" component={YakhchalShort} durationInFrames={YAK_FRAMES} fps={30} width={1080} height={1920} />;
