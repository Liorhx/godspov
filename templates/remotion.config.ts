import { Config } from "@remotion/cli/config";

// 2D cutouts need no WebGL: no --gl flag, no GPU lock. Frames are jpeg; switch to png if the outline rings.
Config.setVideoImageFormat("jpeg");
Config.setOverwriteOutput(true);
