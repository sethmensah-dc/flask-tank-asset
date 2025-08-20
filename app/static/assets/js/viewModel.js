function view3DModel(assetId) {
    console.log("assetId");
    window.location.href = `/view-model?assetId=${assetId}`;
}

document.addEventListener("DOMContentLoaded", function() {
    const urlParams = new URLSearchParams(window.location.search);
    const asset_id = urlParams.get('assetId');
    const formatted_asset_id = asset_id.padStart(3, '0');
    //Hehehe This the work of superhero Cayton Here to fix merge conflicts. DO-NOT Remove this from Production, we need more code memes
    if (asset_id) {
        document.getElementById('3d-viewer').src = `https://project-viewer-bay.vercel.app/oil_tank${formatted_asset_id}`;
    }
});