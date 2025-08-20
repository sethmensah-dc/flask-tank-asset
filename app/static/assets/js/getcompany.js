function getCompanyDetails() {
    // Use the dynamically passed companyId variable
    
    // Check if the companyId is available in sessionStorage
   var companyId=document.getElementById("company_id").value;
//   console.log("Comapny id from company side "+ companyId);
    if (!companyId || companyId === 'default_company_id') {
        console.error('Company ID is not available.');
        return;
    }

    fetch(`/api/company/${companyId}`)
        .then(response => response.json())
        .then(company => {
            console.log('Company details fetched:', company);
            // Display company details
          //  displayCompanyDetails(company);
        })
        .catch(error => console.error('Error fetching company details:', error));
}

function displayCompanyDetails(company_) {
    console.log('From index page company API: Company details:', company_);
    var company = company_;
    localStorage.setItem('companyId', company.id);

    const company_name = document.getElementById('company_name_');
    const Total_Farms_ = document.getElementById('Total_Farms');
    const Total_Assets_ = document.getElementById('TotalAssets');
    const createdAtElement = document.getElementById('created_At');
    const industryElement = document.getElementById('industry_name');
    const assetCountElement = document.getElementById('asset-countFocused');
   // document.getElementById('company_id').value = company.id;

    company_name.innerHTML = company.name;
    Total_Farms_.innerHTML = company.metrics.farms.total;
    Total_Assets_.innerHTML = company.metrics.assets.total;
    industryElement.innerHTML = company.industry;
}
// 
// Call the function when the page loads
document.addEventListener('DOMContentLoaded', function () {
    getCompanyDetails();

    const listViewBtn = document.getElementById('list-view-btn');
    const mapViewBtn = document.getElementById('map-view-btn');
    const listView = document.getElementById('list-view');
    const mapView = document.getElementById('map-view');

    // Switch to List View
    listViewBtn.addEventListener('click', function () {
        listView.style.display = 'block';
        mapView.style.display = 'none';
    });

    // Switch to Map View
    mapViewBtn.addEventListener('click', function () {
        listView.style.display = 'none';
        mapView.style.display = 'block';
    });

    

    const farmList = document.getElementById('farm-list');
    farms.forEach((farm, index) => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${index + 1}</td>
            <td>${farm.name}</td>
            <td>${farm.location}</td>
            <td>
                <button class="btn btn-sm btn-primary">View</button>
                <button class="btn btn-sm btn-secondary">Edit</button>
            </td>
        `;
        farmList.appendChild(row);
    });
});

function editCompanyDetails() {
    $("#EditCompany").modal('show');
}

