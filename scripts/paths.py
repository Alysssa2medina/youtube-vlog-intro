"""Where the videos, models and working files live. Set VLOG_WORK to use another folder."""
import os
BASE=os.path.join(os.path.abspath(os.environ.get("VLOG_WORK") or os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","work")),"")
R=BASE+"bm/"; MODELS=BASE+"m/"; INTRO=BASE+"intro/intro.mov"
