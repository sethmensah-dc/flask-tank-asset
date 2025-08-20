
document.addEventListener("DOMContentLoaded", function() {
    //display_farms(company_id) 
    var farmId =localStorage.getItem("farm_id");
   var comapnyId=localStorage.getItem("company_id");

     console.log(farmId+"/.............."+comapnyId);
    if (farmId) {
        fetch(`/farm/${farmId}/assets`)
            .then(response => response.json())
            .then(farmDetails => {
                if (farmDetails.error) {
                    console.error(farmDetails.error);

                } else {
                   console.log(farmDetails);
                   document.getElementById("farmName").innerText =farmDetails.farm_name;
                   document.getElementById("asset_count").innerText=farmDetails.assets_count;
                   document.getElementById("farm_desc").innerText=farmDetails.farm_description;
            //    console.log(farmDetails);  
                const filteredTanks = farmDetails.assets.filter(asset => {
// Check if the asset type contains "Tank" and the name ends with "Tank"
return asset.asset_type.includes('Tank');
});
const getVlaves =farmDetails.assets.filter(asset =>{
return asset.asset_type.includes('Valve');
});
const compressor =farmDetails.assets.filter(asset =>
{
return asset.asset_type.includes('Compressor');
});
                 document.getElementById("tank_count").innerText=filteredTanks.length; 
                document.getElementById("valves_count").innerText=getVlaves.length;
                document.getElementById("compressor_count").innerText=compressor.length;
                //display assests in the assests table for the current asset
               const assetsTableBody = document.getElementById('itemList');
               assetsTableBody.innerHTML = ''; // Clear existing content
                const items = farmDetails.assets;
    let currentPage = 1;
    const itemsPerPage = 5;
    let filteredItems = [...items];

    function displayItems() {
        $("#itemList").empty();
        let start = (currentPage - 1) * itemsPerPage;
        let end = start + itemsPerPage;
        let paginatedItems = filteredItems.slice(start, end);

        paginatedItems.forEach((asset, index) => {
         const assetRow = document.createElement('tr');
                 assetRow.innerHTML = `
                       <td class="font-size-14 mb-1">${asset.name}</td>
                       <td class="text-muted    mb-0">${asset.asset_type}
                     </td>
                      <td>
                      <a id="AssetDetails" class="btn btn-info AssetDetails">
      <i class="mdi mdi-eye"></i> View 
            </a>
    

        </td>`
           assetRow.querySelector('.AssetDetails').addEventListener('click', function(event) {
               event.preventDefault();
               console.log("Clicked reloading asset to another page");
               localStorage.setItem('Asset_ID_',asset.asset_id);
              window.location.href = `/AssetDashboard/AssetId/${asset.asset_id}`;
           });
           
                    
                
                assetsTableBody.appendChild(assetRow);   });

        $("#pageInfo").text(`Page ${currentPage} of ${Math.max(1, Math.ceil(filteredItems.length / itemsPerPage))}`);
    }

    function handleSearch() {
        let query = $("#searchInput").val().toLowerCase();
        filteredItems = items.filter(item => item.name.toLowerCase().includes(query));
        currentPage = 1; // Reset to first page
        displayItems();
    }

    $("#searchInput").on("input", handleSearch);

    $("#prevBtn").click(function () {
        if (currentPage > 1) {
            currentPage--;
            displayItems();
        }
    });

    $("#nextBtn").click(function () {
        if (currentPage < Math.ceil(filteredItems.length / itemsPerPage)) {
            currentPage++;
            displayItems();
        }
    });

    displayItems(); // Initial render
              
              
             //   farmDetails.assets.forEach(asset => {
                   // const assetRow = document.createElement('tr');
                  //  assetRow.innerHTML = `
               //         <td class="font-size-14 mb-1">${asset.name}</td>
              //          <td class="text-muted    mb-0">${asset.asset_type}
              //          </td>
              //            <td>
      //      //  <i class="mdi mdi-eye"></i> View Details
        //    </button>

      //  </td>`
       //     assetRow.querySelector('.AssetDetails').addEventListener('click', function(event) {
           //     event.preventDefault();
         ///       console.log(asset.name);
          //      window.location.href = `/AssetDashboard/AssetId/${asset.asset_id}`;
          //  });
                    
                
              //      assetsTableBody.appendChild(assetRow);
              //  });
               
                }
            })
            .catch(error => console.error('Error fetching asset details:', error));
   

        }
//display assests in the assests table at the  farm

});
function displayEditAsset(id){
$("#EditAsset").modal('show');

}