function fetchFarmDetails(farmId) {
    if (!farmId) {
        console.error("Farm ID is required to fetch details.");
        return;
    }
    const farmId = document.getElementById("current_farm_id").value;
    // Make an AJAX request to fetch farm details
    fetch(`/farm/${farmId}/full_report`)
        .then(response => {
            if (!response.ok) {
                throw new Error(`Failed to fetch farm details: ${response.statusText}`);
            }
            return response.json();
        })
        .then(data => {
            // sort the farm data based on status 
            
           
            // Handle the farm details
           
            // Example: Update the UI with farm details
            document.getElementById("farm_name_").textContent = data.name || "N/A";
            document.getElementById("description_").textContent = data.description || "No description available";
            document.getElementById("location_").textContent = data.location || "No location available";
            // Add more fields as needed
        })
        .catch(error => {
            console.error("Error fetching farm details:", error);
        });




        //card switching
     // Data for the chart
     var options = {
        series: [{
        name: 'series1',
        data: [31, 40, 28, 51, 42, 109, 100]
      }, {
        name: 'series2',
        data: [11, 32, 45, 32, 34, 52, 41]
      }],
        chart: {
        height: 350,
        type: 'area'
      },
      dataLabels: {
        enabled: false
      },
      stroke: {
        curve: 'smooth'
      },
      xaxis: {
        type: 'datetime',
        categories: ["2018-09-19T00:00:00.000Z", "2018-09-19T01:30:00.000Z", "2018-09-19T02:30:00.000Z", "2018-09-19T03:30:00.000Z", "2018-09-19T04:30:00.000Z", "2018-09-19T05:30:00.000Z", "2018-09-19T06:30:00.000Z"]
      },
      tooltip: {
        x: {
          format: 'dd/MM/yy HH:mm'
        },
      },
      };

      var chart = new ApexCharts(document.querySelector("#weatherChart"), options);
      chart.render();

       
}

document.addEventListener("DOMContentLoaded", function () {
    // Retrieve the current farm_id from the hidden input field
    const farmId = document.getElementById("farm_id").value;

    console.log("Current Farm ID:", farmId);

    // Example: Use farm_id to dynamically load data
    function loadFarmData() {
       
        fetch(`/farm/${farmId}/full_report`)
            .then(response => response.json())
            .then(data => {
                console.log("Assets for Farm:", data);
                // Populate the table or perform other actions with the data
            })
            .catch(error => console.error("Error fetching farm data:", error));
    }

    // Call the function to load farm data
    loadFarmData();
});

