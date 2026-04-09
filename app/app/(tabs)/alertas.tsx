import { FlatList, View, Text, TouchableOpacity } from 'react-native';
import { useGlobalStore } from '../../store/useGlobalStore';
import { useMemo, useEffect } from 'react';
import { Ionicons } from '@expo/vector-icons';
import { GlassCard } from '../../components/GlassCard';

const ICONS: Record<string, keyof typeof Ionicons.prototype.props.name | string> = {
  alerta: 'warning',
  fuga: 'water',
  info: 'information-circle',
  accion: 'build'
};

const COLORS: Record<string, string> = {
  alerta: '#ef4444',
  fuga: '#3b82f6',
  info: '#10b981',
  accion: '#f59e0b'
};

export default function AlertasScreen() {
  const { alertas, pushNotif, fetchAlertas } = useGlobalStore();

  useEffect(() => {
    fetchAlertas();
  }, []);

  const filtered = useMemo(() => alertas.filter(a => !a.leida), [alertas]);
  const unreadCount = filtered.length;

  const dismiss = (id: string) => {
    const store = useGlobalStore.getState();
    const newAlertas = store.alertas.map(a => a.id === id ? { ...a, leida: true } : a);
    useGlobalStore.setState({ alertas: newAlertas });
  };

  return (
    <View className="flex-1 bg-fondo p-4">
      <View className="flex-row justify-between items-center mb-6 mt-4">
        <Text className="text-white text-3xl font-bold">Alertas</Text>
        {unreadCount > 0 && (
          <View className="bg-rojo px-2 py-1 rounded-full">
            <Text className="text-white text-xs font-bold">{unreadCount} NUEVAS</Text>
          </View>
        )}
      </View>

      <FlatList
        data={filtered}
        keyExtractor={(item) => item.id}
        // @ts-ignore
        showsVerticalScrollIndicator={false}
        renderItem={({ item }) => (
          <TouchableOpacity onPress={() => dismiss(item.id)}>
            <GlassCard className="flex-row items-center border-l-4" style={{ borderLeftColor: COLORS[item.tipo] || '#00e5ff' }}>
              <View className="bg-white/5 p-3 rounded-full mr-4">
                <Ionicons 
                  // @ts-ignore
                  name={ICONS[item.tipo] || 'notifications'} 
                  size={24} 
                  color={COLORS[item.tipo] || '#00e5ff'} 
                />
              </View>
              <View className="flex-1">
                <Text className="text-white font-bold text-lg">{item.titulo}</Text>
                <Text className="text-gray-400 text-sm" numberOfLines={2}>{item.mensaje}</Text>
                <Text className="text-gray-500 text-xs mt-1">
                  <Ionicons name="time-outline" size={10} /> {item.timestamp.slice(11, 16)}
                </Text>
              </View>
            </GlassCard>
          </TouchableOpacity>
        )}
        ListEmptyComponent={
          <View className="items-center justify-center mt-20">
            <Ionicons name="checkmark-circle-outline" size={80} color="#1a1a1a" />
            <Text className="text-gray-600 text-lg mt-4">Todo está bajo control</Text>
          </View>
        }
      />
    </View>
  );
}

