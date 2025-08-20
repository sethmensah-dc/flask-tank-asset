document.addEventListener("DOMContentLoaded", function () {
    const id =document.getElementById("farmId").value;
  
    $.ajax({
        url:`/api/asset/${id}`, // your backend endpoint
        method: 'GET',
        dataType: 'json',
        success: function (data) {
          console.log(data);
          document.getElementById('asset_name').innerText = data.name;

          document.getElementById('description').innerText = data.description;
          document.getElementById('material').innerText = data.specifications.material;
          document.getElementById('type_description').innerText = data.type.description;
          document.getElementById('type_name').innerText = data.type.name;
          document.getElementById('capacity').innerText = data.specifications.capacity;
          document.getElementById('content_level').innerText = data.specifications.current_volume;
          document.getElementById('asset_location').innerHTML = data.location.city;
          
          const tbody = $('#eventsTable');

          data.events.forEach(event => {
            const row = `
              <tr>
                
                <td>${event.description}</td>
                <td>${event.performed_by}</td>
                <td>${event.status}</td>
                <td>${event.start_date}</td>
                <td>${event.end_date}</td>
                <td>${event.created_at}</td>
              </tr>`;
            tbody.append(row);
          });
         },
        error: function (xhr, status, error) {
          console.error('Error:', error);
          $('#result').text('Error fetching data.');
        }
      });
    });
   function fetchLatestMqttMessage() {
    $.get('/fetch_mqtt_messages', function (response) {
        if (response.success && response.messages.length > 0) {
            let latestMsg = response.messages[response.messages.length - 1]; // Get the last received message
            $('#mqtt_temp').text(latestMsg.message); // Update the <p> element with the message text only
        }
    });
}

// Refresh the latest message every 3 seconds
setInterval(fetchLatestMqttMessage, 3000);



function fetchAssetDetails(assetId) {
    fetch(`/api/tank/${assetId}`)
        .then(response => response.json())
        .then(data => {
            // Handle the asset details data
            console.log('Asset details:', data);
            // You can update the UI with the fetched details here
        })
        .catch(error => console.error('Error fetching asset details:', error));
}
function displayAssetLifcycle(data) {
    data = JSON.stringify(data);





}

function filterMaintenanceByMonth(data) {
    // Initialize an object to store the count for each month
    const maintenanceByMonth = {};

    // Iterate through the events
    data.forEach(event => {
        // Check if the event is a maintenance activity
        // Extract the month from the start_date
        const date = new Date(event.start_date);
        const month = date.toLocaleString('default', { month: 'long' });

        // Increment the count for this month
        if (maintenanceByMonth[month]) {
            maintenanceByMonth[month]++;
        } else {
            maintenanceByMonth[month] = 1;
        }

    });

    // Convert the object to an array of [month, count] pairs
    const maintenanceSummary = Object.entries(maintenanceByMonth);

    // Sort the array by month (assuming you want January first, etc.)
    maintenanceSummary.sort((a, b) => {
        const months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
        return months.indexOf(a[0]) - months.indexOf(b[0]);
    });

    return maintenanceSummary;
}


// Example usage:
document.addEventListener("DOMContentLoaded", function () {
    // Assuming you have your data in a variable called 'assetData'
    const assetData = [
        {
            "created_at": "2025-03-20 08:59:00",
            "description": "Maintenance activity on 2024-11-03",
            "end_date": "2024-11-07",
            "id": "e74801f8-a9f3-4bb8-a99b-1bd259",
            "performed_by": "Sarah Wilson",
            "start_date": "2024-11-03",
            "status": "completed",
            "type_id": "2"
        },
        {
            "created_at": "2025-03-20 08:59:00",
            "description": "Maintenance activity on 2024-09-20",
            "end_date": "2024-09-23",
            "id": "ec810688-7e14-4e4f-9ce2-0afde3",
            "performed_by": "Sarah Wilson",
            "start_date": "2024-09-20",
            "status": "scheduled",
            "type_id": "3"
        }
    ];

    const maintenanceSummary = filterMaintenanceByMonth(assetData);
    console.log(maintenanceSummary);

    // You can now use this summary to update your UI, for example:
    // const summaryContainer = document.getElementById('maintenanceSummary');
    //if (summaryContainer) {
    //summaryContainer.innerHTML = maintenanceSummary.map(([month, count]) => 
    //    `<p>${month}: ${count} maintenance event(s)</p>`
    //   ).join('');
    // }
});
