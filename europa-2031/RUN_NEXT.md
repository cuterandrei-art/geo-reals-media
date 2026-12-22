# RUN_NEXT — one episode per session, E7 → E20

Each run makes ONE episode: the lowest number in 7–20 that has no `captions/epNN.json` and no fresh lock.
1. **Lock.** If `locks/epNN` exists and is younger than 5 h (compare the UTC time written inside), another session is on it: stop, do not take the next one (episodes continue each other's story). If it is older, take it over: read `episodes/epNN/`, reuse whatever was already pushed. Write the lock (UTC time), commit, push. If the push is rejected, pull and check the lock again.
2. **Story.** Series bible: claude.ai/artifact/8jk7u9kimcC9QG4zSbCTsQ (this episode's row + "Decise"). 90-day plan (E7–E14 titles, keywords, explainer): claude.ai/artifact/Cjpct6d7DVtkLrW4KUDbsK. Continuity: read the last two chapters of the previous episode's `script.py` and its `EVENTS`.
3. **Make it** with the skill `europa-2031-episod` and README.md. 9–11 minutes, 10 chapters. Push `script.py` as soon as it is written, then the tail, so a cut-off run can be resumed.
4. **Camera.** Andrei rejected the punch-in zooms. In 9:16: no zoom cuts inside a scene, no extreme close-up at the start of a part; one slow push per scene. `python3 engine/patch_tail.py ep_tail.py` removes them: run it before rendering and check that `_PUNCH` is no longer used in `shot_cam`.
5. **Parts** are numbered 6·(N−1)+1 … 6·N, 45–75 s, max 25 MB each (re-encode with crf 23–25 if larger). Push them to `epNN/`.
6. **Captions.** Write `captions/epNN.json` in the format of `captions/ep06.json` LAST, after the parts are live on raw.githubusercontent.com (HTTP 200). Its presence means "episode done". Then delete the lock.
7. **Do not post or schedule anything.** The daily queue task feeds Buffer from `captions/`. Metricool is out of quota: do not use it.
8. Deliver the 16:9 video (≤ 60 MB) and the zip, then one short Romanian summary ("A.I.", never "AI").
9. When E20 is done, disable the scheduled task that started the run (update_trigger enabled=false).
