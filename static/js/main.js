document.addEventListener('DOMContentLoaded', () => {
  const regionSelect = document.getElementById('regionSelect');
  const districtSelect = document.getElementById('districtSelect');
  if (regionSelect && districtSelect) {
    regionSelect.addEventListener('change', async () => {
      districtSelect.innerHTML = '<option value="">Loading...</option>';
      const response = await fetch(`/api/local-governments/${encodeURIComponent(regionSelect.value)}`);
      const districts = await response.json();
      districtSelect.innerHTML = '<option value="">Select District</option>';
      districts.forEach((district) => {
        const option = document.createElement('option');
        option.value = district;
        option.textContent = district;
        districtSelect.appendChild(option);
      });
    });
  }

  const statusSelect = document.getElementById('statusSelect');
  if (statusSelect) {
    statusSelect.addEventListener('change', async () => {
      if (!statusSelect.value) return;
      const response = await fetch(statusSelect.dataset.url, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({ admission_status: statusSelect.value })
      });
      const result = await response.json();
      if (result.success) {
        document.getElementById('statusText').textContent = result.status;
        const badge = document.getElementById('statusBadge');
        badge.textContent = result.status;
        badge.className = `badge ${result.status}`;
      } else {
        alert(result.message || 'Status update failed');
      }
    });
  }
});
