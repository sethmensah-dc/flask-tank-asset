document.addEventListener('DOMContentLoaded', async function () {
    try {
        // const companyId = "{{ session.get('company_id', 'default_company_id') }}";
        // const company_id = localStorage.getItem('company_id'); 
        // console.log("Company2 ID from USER SESSION" + companyId);
        
        // Fetch farm data from the API
        const response = await fetch('/api/company/' + companyId); // Replace <company_id> with the actual company ID
        const data = await response.json();

        // Extract farms from the API response
        const farms = data.farms;
        
        // Map the farms to markers
        const markers = farms.map(farm => ({
            name: `${farm.name}, ${farm.location?.city || 'Unknown City'}, ${farm.location?.country || 'Unknown Country'}`,
            coords: farm.location?.coordinates
                ? [farms.location.coordinates.latitude, farms.location.coordinates.longitude]
                : [0, 0],
               // Default coordinates if missing
            style: {
                initial: {
                    image: '/static/assets/images/aim_images/farm_icon.png' // Path to the farm_icon.png image
                }
            }
        }));

        // Initialize the map
        const map = new jsVectorMap({
            selector: '#company-map', // Target the div with id="company-map"
            markerStyle: {
                initial: {
                  // Add default image marker.
                  image: '/static/assets/images/aim_images/farm_icon.png'
                }
              },
            markers: markers
        });
    } catch (error) {
        console.error('Error fetching farm data:', error);
    }
});