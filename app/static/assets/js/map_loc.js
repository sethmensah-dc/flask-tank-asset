const company_map = new jsVectorMap({
    // Notice: you should declare a list of markers to apply series configuration.
    markers: [
      { coords: [61, 105] },
      { coords: [72, -42] },
      { coords: [56, -106] },
      { coords: [31.5, 34.8] },
      { coords: [-14.2350, -51.9253] },
      { coords: [35.8617, 104.1954] }
    ],
    series: {
      markers: [{
        attribute: "fill",
        legend: {
          title: "Something (marker)",
        },
        scale: {
          "mScale1": "#ffc371",
          "mScale2": "#c79efd",
        },
        values: {
          // Notice: the key must be a number of the marker.
          0: "mScale1",
          1: "mScale2",
          2: "mScale2"
        }
      }]
    }
  })