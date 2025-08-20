// Define company_id as a global variable
//display_farms();
function getfarmlocationdata() {
    var company_id = document.getElementById("company_id").value;
    console.log(company_id);
    fetch(`/api/company/${company_id}/farms/top`)
        .then(response => response.json())
        .then(data_ => {
            localStorage.setItem("Farm_Locations", JSON.stringify(formatLocations(data_)));


        });
}

function display_farms() {
    var company_id = document.getElementById("company_id").value;
    alert(company_id);

    document.getElementById("Farms").classList.add("d-none");

    fetch(`/api/company/${company_id}/farms/top`)
        .then(response => response.json())
        .then(data_ => {

            // console.log(data_ + "\n" + company_id);

            const assetsTableBody = document.getElementById('assets-table-body');
            assetsTableBody.innerHTML = ''; // Clear existing content

            data_.forEach(farm => {
                const farmRow = document.createElement('tr');
                const statusClass = farm.status === 'active'
                    ? 'mdi mdi-check-circle text-success'
                    : farm.status === 'inactive'
                        ? 'mdi mdi-close-circle text-danger'
                        : 'mdi mdi-alert-circle text-warning'; // Third option for other statuses
                farmRow.innerHTML = `
                    <td>
                        <h5 class="font-14 my-1 fw-normal">${farm.name}</h5>
                        <span class="text-muted font-13">Name</span>
                    </td>
                    <td>
                        <h5 class="font-14 my-1 fw-normal"><i class="${statusClass}"></i></h5>
                        <span class="text-muted font-13">Status: ${farm.status}</span>
                    </td>
                    <td>
                        <h5 class="font-14 my-1 fw-normal">${farm.location.city}, ${farm.location.country}</h5>
                        <span class="text-muted font-13">Location</span>
                    </td>
                    <td>
                        <button class="btn btn-primary btn-sm fetch-details" data-farm-id="${farm.id}">
                            <i class="mdi mdi-eye"></i> View Details
                        </button>

                        <button class="btn btn-secondary btn-sm edit-farm" onclick="showEditFarmModal('${farm.id}');" >
                            <i class="mdi mdi-pencil"></i> Edit
                        </button>

                    </td>
                `;
                farmRow.querySelector('.fetch-details').addEventListener('click', (e) => {
                    e.stopPropagation();
                    localStorage.setItem("farm_id", farm.id);
                    localStorage.setItem("company_id", company_id);
                    window.location.href = `/farm-dashboard/farm/${farm.id}/company/${company_id}`;
                });

                // Add event listener for the Edit button


                assetsTableBody.appendChild(farmRow);
            });
        })
        .catch();
}//);
function display_farms_manage_asset(company_id) {
    //var company_id = document.getElementById("company_id").value;
    console.log(company_id);
    //document.addEventListener("DOMContentLoaded", function() {
    // Fetch top farms
    document.getElementById("company-details").classList.add("d-none");
    document.getElementById("Farms").classList.remove("d-none");

    fetch(`/api/company/${company_id}/farms/top`)
        .then(response => response.json())
        .then(data_ => {

            // localStorage.setItem("Farm_Locations", JSON.stringify(formatLocations(data_) ));
            console.log(data_ + "\n" + company_id);

            const assetsTableBody = document.getElementById('assets-table-body');
            assetsTableBody.innerHTML = ''; // Clear existing content

            data_.forEach(farm => {
                const farmRow = document.createElement('tr');
                const statusClass = farm.status === 'active'
                    ? 'mdi mdi-check-circle text-success'
                    : farm.status === 'inactive'
                        ? 'mdi mdi-close-circle text-danger'
                        : 'mdi mdi-alert-circle text-warning'; // Third option for other statuses
                farmRow.innerHTML = `
                    <td>
                        <h5 class="font-14 my-1 fw-normal">${farm.name}</h5>
                        <span class="text-muted font-13">Name</span>
                    </td>
                    <td>
                        <h5 class="font-14 my-1 fw-normal"><i class="${statusClass}"></i></h5>
                        <span class="text-muted font-13">Status: ${farm.status}</span>
                    </td>
                    <td>
                        <h5 class="font-14 my-1 fw-normal">${farm.location.city}, ${farm.location.country}</h5>
                        <span class="text-muted font-13">Location</span>
                    </td>
                    <td>
                        <button class="btn btn-primary btn-sm fetch-details" data-farm-id="${farm.id}">
                            <i class="mdi mdi-eye"></i> View Details
                        </button>

                        <button class="btn btn-secondary btn-sm edit-farm" onclick="showEditFarmModal('${farm.id}');" >
                            <i class="mdi mdi-pencil"></i> Edit
                        </button>
                          <button class="btn btn-warning btn-sm edit-farm" onclick="AddAsset('${farm.id}');" >
                            <i class="mdi mdi-plus"></i> Add Assets
                        </button>
                        
                    </td>
                `;
                farmRow.querySelector('.fetch-details').addEventListener('click', (e) => {
                    e.stopPropagation();
                    localStorage.setItem("farm_id", farm.id);
                    localStorage.setItem("company_id", company_id);
                    window.location.href = `/farm-dashboard/farm/${farm.id}/company/${company_id}`;
                });

                // Add event listener for the Edit button


                assetsTableBody.appendChild(farmRow);
            });
        })
        .catch();
}//);

function getCurrentCompanyId() {
    // Implement your logic to get the company ID
    // This could be from URL parameters, localStorage, or a global variable
    return localStorage.getItem('company_id') || 'default-company-id';
}


function formatLocations(data) {
    return data.map(farm => ({
        position: {
            lat: farm.location.coordinates.latitude,
            lng: farm.location.coordinates.longitude
        },
        title: `${farm.location.city}, ${farm.location.country}`,
        url: `/farm-dashboard/farm/${farm.id}/company/${farm.company_id}` // Dynamic URL for the farm dashboard
    }));
}

function show_Add_Farm_Modal() {
    $('#addFarm').modal('show');

}

//Retrieve JSON data from local storage

function openEditFarmModal(farm) {
    document.getElementById('farmId').value = farm.id;
    document.getElementById('farmName').value = farm.name;

    // Show the modal
    const editFarmModal = new bootstrap.Modal(document.getElementById('editFarmModal'));
    editFarmModal.show();
}
function openEditFarmModal(farm) {
    document.getElementById('farmId').value = farm.id;
    document.getElementById('farmName').value = farm.name;

    // Show the modal
    const editFarmModal = new bootstrap.Modal(document.getElementById('editFarmModal'));
    editFarmModal.show();
}

function redirectToEditFarm(farmId) {
    // Redirect to the edit farm page with the farm ID as a query parameter
    window.location.href = `/edit-farm?farm_id=${farmId}`;
}

/**
 * Displays the "Edit Farm" modal and populates it with the details of the specified farm.
 * Fetches farm details from the server using the provided farm ID and updates the modal fields.
 * Allows the user to edit the farm details and save the changes.
 *
 * @param {number|string} id - The unique identifier of the farm to be edited.
 */
function showEditFarmModal(id) {

    var farmId = id;
    // Clear any existing data in the modal
    //document.getElementById('farmId').value = '';
    //document.getElementById('farmLayout').value = '';
    //document.getElementById('farm3DModel').value = '';

    // Show the modal

    // Fetch farm details using the provided ID
    fetch(`/api/find-farm/${farmId}`)
        .then(response => response.json())
        .then(data => {

            // Populate the modal fields with the fetched data
            // document.getElementById('farm_company_id').value = data.id;
            // document.getElementById('farm_id').value = data.farm_id;
            // document.getElementById('farm_loc_name').value = data.location.name; // Handle null case
            // document.getElementById('farm_address').value = data.location.address; // Handle null case
            // document.getElementById('farm_city').value = data.location.city; // Handle null case
            // document.getElementById('farm_country').value = data.location.country; // Handle null case
            // document.getElementById('farm_latitude').value = data.location.latitude; // Handle null case
            // document.getElementById('farm_longitude').value = data.location.longitude; // Handle null case
            // document.getElementById('farm_name').value = data.name; // Handle null case
            // document.getElementById('farm_description').value = data.description; // Handle null case


            $('#EditFarm').modal('show');
            // Add event listener for the save button
            document.getElementById('EditFarmBtn').onclick = function () {
                console.log('farm_button_clicked');
                const Farm_Request = {
                    // farm_id: data.farm_id,
                    // name: document.getElementById('farm_name').value,
                    // location_name: document.getElementById('farm_loc_name').value,
                    // longitude: document.getElementById('farm_longitude').value,
                    // latitude: document.getElementById('farm_latitude').value,
                    // city: document.getElementById('farm_city').value,
                    // country: document.getElementById('farm_country').value,
                    // address: document.getElementById('farm_address').value,
                    // description: document.getElementById('farm_description').value,
                    // location_id: data.location.id,
                    // company_id: document.getElementById("company_id").value
                };
                console.log(Farm_Request);
                // Set the request headers
                $.ajax({
                    url: '/api/save-farm',// Replace this with your actual API endpoint
                    method: 'POST',
                    dataType: 'application/json',
                    contentType: 'application/json',
                    data: JSON.stringify(Farm_Request),
                    success: function (data) {
                        console.log(data);


                    },
                    error: function (xhr, status, error) {
                        console.error(status + error + xhr);

                    }
                });
                display_farms();
                $('#EditFarm').modal('hide');

            }
            //display a success message

        });


}


//Add Farm
function showSaveFarmModal(id) {
    const comapnyId = id;
    $('#AddFarm').modal('show');
    // Add event listener for the save button
    document.getElementById('saveFarmBtn').onclick = function () {
        alert("clicked");
        const Farm_Request = {
            farm_id: "",
            name: document.getElementById('farm_name_save').value,
            location_name: document.getElementById('farm_loc_name_save').value,
            longitude: document.getElementById('farm_longitude_save').value,
            latitude: document.getElementById('farm_latitude_save').value,
            city: document.getElementById('farm_city_save').value,
            country: document.getElementById('farm_country_save').value,
            address: document.getElementById('farm_address_save').value,
            description: document.getElementById('farm_description_save').value,
            location_id: 1,
            company_id: id
        };
        console.log(Farm_Request);
        // Set the request headers
        $.ajax({
            url: '/api/save-farm',// Replace this with your actual API endpoint
            method: 'POST',
            dataType: 'application/json',
            contentType: 'application/json',
            data: JSON.stringify(Farm_Request),
            success: function (data) {
                $('#AddFarm').modal('hide');

                display_farms_manage_asset(id);


            },
            error: function (xhr, status, error) {
                display_farms_manage_asset(id);
                $('#AddFarm').modal('hide');

                console.error(status + error + xhr);

            }
        });

        $('#EditFarm').modal('hide');

    }
    //display a success message




}
function AddAsset(farm_id) {
    // Redirect to the add asset page with the farm ID as a query parameter
    window.location.href = `/assets-import/farm/${farm_id}`;
}
//farm request to url using javascript function

document.addEventListener("DOMContentLoaded", function () {
    // Get the current farm ID from the hidden input field or another source
    const Farm_id = document.getElementById("current_farm_id").value;

    // Save the Farm ID to session storage
    sessionStorage.setItem("Farm_id", Farm_id);

    // Log to confirm it was saved
    console.log("Farm ID saved to session:", sessionStorage.getItem("Farm_id"));

    // Fetch data from the new API
    $.ajax({
        url: `/farm/${Farm_id}/full_report`, // Updated API endpoint
        method: 'GET',
        contentType: 'application/json',
        success: function (response) {
            
           // Group by events.status
            const assets = response[0].assets;
            display_events_based_on_date(response);
            
            const groupedByEventStatus = {};

           

            // Access the assets array from the first object in data
            
            // Count tanks based on their status
            const statusCounts = assets.reduce((acc, asset) => {
              const status = asset.status;
              if (!acc[status]) {
                acc[status] = 0;
              }
              acc[status]++;
              return acc;
            }, {});
            
            console.log("Tank count by status:", statusCounts);
             document.getElementById("active_assets_count").innerText = statusCounts.Active || 0;
            document.getElementById("scheduled_events_count").innerText = statusCounts.Inactive || 0;
            document.getElementById("maintenace_events_count").innerText = statusCounts.Maintenance || 0;
            // Output the result
           
            const farmData = response[0];

            if (document.getElementById("farm_name_")) {
                document.getElementById("farm_name_").innerText = farmData.name || "N/A";
            }
            if (document.getElementById("farm_desc")) {
                document.getElementById("farm_desc").innerText = farmData.description || "N/A";
            }
            if (document.getElementById("farm_loc_name_")) {
                document.getElementById("farm_loc_name_").innerText = farmData.name || "N/A";
            }
            if (document.getElementById("farm_address_")) {
                document.getElementById("farm_address_").innerText = farmData.location?.address || "N/A";
            }
            if (document.getElementById("farm_city_")) {
                document.getElementById("farm_city_").innerText = farmData.location?.city || "N/A";
            }
            if (document.getElementById("farm_country_")) {
                document.getElementById("farm_country_").innerText = farmData.location?.country || "N/A";
            }
            if (document.getElementById("farm_latitude_")) {
                document.getElementById("farm_latitude_").innerText = farmData.location?.latitude || "N/A";
            }
            if (document.getElementById("farm_longitude_")) {
                document.getElementById("farm_longitude_").innerText = farmData.location?.longitude || "N/A";
            }
            if (document.getElementById("farm_status_")) {
                document.getElementById("farm_status_").innerText = farmData.status || "N/A";
            }
            if (document.getElementById("assetTotalCount_")) {
                document.getElementById("assetTotalCount_").innerText = farmData.asset_count || "N/A";

            }
            if (document.getElementById("farm_updated_at_")) {
                document.getElementById("farm_updated_at_").innerText = farmData.updated_at || "N/A";
            }
            if (document.getElementById("farm_company_id_")) {
                document.getElementById("farm_company_id_").innerText = farmData.company_id || "N/A";
            }
            if (document.getElementById("farm_id_")) {
                document.getElementById("farm_id_").innerText = farmData.farm_id || "N/A";
            }
            if (document.getElementById("farm_layout_")) {
                document.getElementById("farm_layout_").innerText = farmData.layout || "N/A";
            }
            if (document.getElementById("farm_3d_model_")) {
                document.getElementById("farm_3d_model_").innerText = farmData.model || "N/A";
            }
            if (document.getElementById("farm_pdf_")) {
                document.getElementById("farm_pdf_").innerText = farmData.pdf_url || "N/A";
                document.getElementById("farm_pdf_").href = farmData.pdf_url || "#";
            }


            // Handle asset statuses
            const assetStatusSummary = farmData.asset_status_summary;
            assetStatusSummary.forEach(statusSummary => {
                console.log(`Asset Status: ${statusSummary.status}, Count: ${statusSummary.asset_count}`);

                const activeAssetsElement = document.getElementById("active_assets_count");
                const maintenanceAssetsElement = document.getElementById("maintenance_assets_count");
                const outOfServiceAssetsElement = document.getElementById("out_of_service_assets_count");

                if (statusSummary.status === "Active" && activeAssetsElement) {
                    activeAssetsElement.innerHTML = statusSummary.asset_count || "N/A";
                } else if (statusSummary.status === "Inactive" && maintenanceAssetsElement) {
                    maintenanceAssetsElement.innerHTML = statusSummary.asset_count || "N/A";
                } else if (statusSummary.status === "Maintenance" && outOfServiceAssetsElement) {
                    outOfServiceAssetsElement.innerHTML = statusSummary.asset_count || "N/A";
                }
            });
          //

            // Handle event statuses
            const eventStatusSummary = farmData.event_status_summary;
            eventStatusSummary.forEach(statusSummary => {
                console.log(`Event Status: ${statusSummary.status}, Count: ${statusSummary.event_count}`);

                const completedEventsElement = document.getElementById("completed_events_count");
                const inProgressEventsElement = document.getElementById("in_progress_events_count");
                const scheduledEventsElement = document.getElementById("scheduled_events_count");

                if (statusSummary.status === "completed" && completedEventsElement) {
                    completedEventsElement.innerText = statusSummary.event_count || "N/A";
                } else if (statusSummary.status === "in_progress" && inProgressEventsElement) {
                    inProgressEventsElement.innerText = statusSummary.event_count || "N/A";
                } else if (statusSummary.status === "scheduled" && scheduledEventsElement) {
                    scheduledEventsElement.innerText = statusSummary.event_count || "N/A";
                }
            });

            // Populate the assets table
            const assetsTableBody = document.getElementById("assets-table-body");
            assetsTableBody.innerHTML = ""; // Clear existing rows

            farmData.assets.forEach((asset, index) => {
                const row = `
                    <tr>
                        <td>${index + 1}</td>
                        <td>${asset.name || "N/A"}</td>
                        <td>${asset.type || "N/A"}</td>
                        <td>${asset.status || "N/A"}</td>
                        <td>${asset.capacity || "N/A"}</td>
                        <td>${asset.material || "N/A"}</td>
                        <td>${asset.content || "N/A"}</td>
                       <td ><a href='/AssetDashboard/AssetId/${asset.asset_id}' class='btn btn-primary '>Details </td>
                    </tr>
                `;
                assetsTableBody.insertAdjacentHTML("beforeend", row);
            });

            // Extract asset names and current volumes for the chart
            const assetNames = farmData.assets.map(asset => asset.name || "Unnamed Asset");
            const assetVolumes = farmData.assets.map(asset => asset.current_volume || 0);

            // Draw the bar chart
            drawBarChart(assetNames, assetVolumes);
        },



        error: function (xhr, status, error) {
            console.error("Error fetching farm data:", status, error, xhr);
        }
    });

});

// Function to draw the bar chart
function drawBarChart(labels, data) {
    const ctx = document.getElementById("assetVolumeChart").getContext("2d");
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels, // Asset names
            datasets: [{
                label: 'Current Volume (m³)',
                data: data, // Current volumes
                backgroundColor: 'rgba(54, 162, 235, 0.6)',
                borderColor: 'rgba(54, 162, 235, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Volume (m³)'
                    }
                },
                x: {
                    title: {
                        display: true,
                        text: 'Assets'
                    }
                }
            },
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            }
        }
    });
}

function display_events_based_on_date(data){
    console.log(data);
   
    //const targetDate = new Date("2025-01-01");
    
    const filteredAssets = data[0].assets
      .map(asset => {
        console.log(asset);
        // Filter events after the target date
        const filteredEvents = asset.events.filter(event => {
         
          const eventDate = new Date(event.date); // assuming each event has a 'date' field
          return eventDate;
        });
    
        // Return asset only if it has filtered events
        if (filteredEvents.length > 0) {
          return {
            ...asset,
            events: filteredEvents
          };
        }
    
        return null;
      })
      .filter(asset => asset !== null);
    
    console.log(filteredAssets);

}

