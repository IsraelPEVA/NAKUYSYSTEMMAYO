import { FlatList } from 'react-native/Libraries/Lists/FlatList';
import { View, Text, TouchableOpacity } from 'react-native';

import { useGlobalStore } from '../../store/useGlobalStore';
import { useMemo } from 'react';

const ICONS = {
  alerta: '⚠️',
  fuga: '💧',
  info: 'ℹ️',
  accion: '🔧'
};

export default function AlertasScreen() {
  const { alertas, pushNotif } = useGlobalStore();

  const filtered = useMemo(() => alertas.filter(a => !a.leida), [alertas]);
  const unreadCount = filtered.length;

  const dismiss = (id: string) => {
    const store = useGlobalStore.getState();
    const newAlertas = store.alertas.map(a => a.id === id ? { ...a, leida: true } : a);
    useGlobalStore.setState({ alertas: newAlertas });
  };

  return (
    <View className="flex-1 bg-[#0d0d0d] p-4">
      <Text className="text-white text-2xl font-bold mb-4">Alertas ({unreadCount})</Text>
      <FlatList
        data={filtered}
        keyExtractor={(item) => item.id}
        renderItem={({ item }) => (
          <TouchableOpacity 
            className="bg-[#1a1a1a] p-4 rounded-lg mb-2 border-l-4 border-[#00e5ff]"
            onPress={() => dismiss(item.id)}
          >
            <Text className="text-white font-bold text-lg">{ICONS[item.tipo]} {item.titulo}</Text>
            <Text className="text-gray-400 text-sm">{item.mensaje}</Text>
            <Text className="text-gray-500 text-xs mt-1">{item.timestamp.slice(0, 16)}</Text>
          </TouchableOpacity>
        )}
        ListEmptyComponent={<Text className="text-gray-500 text-center mt-8">No hay alertas</Text>}
      />
      <TouchableOpacity 
        className="bg-[#00e5ff] p-3 rounded-lg mt-4"
        onPress={() => pushNotif('Test Alerta', 'Prueba de notificación', 'alerta')}
      >
        <Text className="text-black font-bold text-center">Test Alerta</Text>
      </TouchableOpacity>
    </View>
  );
}

