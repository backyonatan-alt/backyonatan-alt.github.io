# Live trains

Code copied from the Ben Gurion 3D map (https://bengurion.yonatanback.com), where Israel
Railways trains run live on the map. Nothing on this site uses it yet.

## Files

- `rail.js` works out where each train is. It joins the track into one network, snaps each
  reported position onto it, and runs the train on at its last speed until the next report
  (at most 2 minutes), stopping it at its stations. It hides trains that keep sending the same
  spot, matches each train to its trip in the timetable, and works out its delay from where it
  is against that timetable. It also lists the next trains from a station. It draws nothing,
  so it runs and is tested on its own. It sets `window.RailLogic`.
- `train.js` draws one double-deck coach in 3D on a canvas, with a cab at either end, windows,
  doors and lit windows at night. It sets `window.TrainArt`. It needs the map's camera, so
  outside the map it needs a small projection of its own.

## Where the data comes from

- **Train positions and the timetable:** the Ministry of Transport's open SIRI data, read
  through Hasadna's Open Bus API (https://open-bus-stride-api.hasadna.org.il/docs). No key is
  needed. Positions arrive one to two minutes late.
- **The track:** OpenStreetMap (ODbL), main lines only, with tunnels marked.
- **Stations:** a table made by hand from a day of timetable data, with Hebrew and English names.

Credit both the Ministry of Transport and Hasadna's Open Bus wherever this data is shown.

The map's own project keeps the tests (`tests/test_rail.mjs`) and the server side that asks
the API every minute.
